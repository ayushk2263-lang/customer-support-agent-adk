# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import os
import google.auth
from google.auth.exceptions import DefaultCredentialsError
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

from google.adk.agents import Agent, LlmAgent
from google.adk.apps import App
from google.adk.models import Gemini
from google.adk.workflow import Workflow, START
from google.adk.events.event import Event
from google.adk.agents.context import Context
from google.genai import types
from pydantic import BaseModel, Field

# Try to initialize GCP credentials for Vertex AI.
# If credentials are not found, default to Google AI Studio (using GEMINI_API_KEY).
project_id = None
if os.getenv("VERCEL") != "1":
    try:
        _, project_id = google.auth.default()
    except DefaultCredentialsError:
        pass

if project_id:
    os.environ["GOOGLE_CLOUD_PROJECT"] = project_id
    os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
    os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "True"
else:
    os.environ["GOOGLE_GENAI_USE_VERTEXAI"] = "False"

# Configure the Gemini model
model = Gemini(
    model="gemini-2.5-flash",
    retry_options=types.HttpRetryOptions(attempts=3),
)


# 1. Pydantic schema for classification output
class ClassificationResult(BaseModel):
    is_shipping_related: bool = Field(
        description="True if the query is related to shipping (rates, tracking, delivery, returns). False if it is unrelated."
    )
    reason: str = Field(
        description="Reasoning behind why the query is classified as shipping-related or not."
    )


# 2. Classifier Agent: Uses structured output to classify the user query
classifier_agent = LlmAgent(
    name="classifier_agent",
    model=model,
    instruction=(
        "Classify the user's query. Determine if it is related to shipping "
        "(such as rates, tracking, delivery, returns) or unrelated. "
        "Be conservative: if it has any connection to shipping, mark it as True."
    ),
    output_schema=ClassificationResult,
)


# 3. Route Selector: Reads the classifier's output and determines the graph route
def route_selector(node_input: dict | None) -> Event:
    if not node_input:
        return Event.model_validate({"route": "decline"})

    is_related = node_input.get("is_shipping_related", False)
    if is_related:
        return Event.model_validate({"route": "shipping"})
    return Event.model_validate({"route": "decline"})


# 4. Shipping FAQ Agent: Answers questions about shipping (mode="single_turn" is required for non-START routing)
shipping_faq_agent = LlmAgent(
    name="shipping_faq_agent",
    model=model,
    mode="single_turn",
    instruction=(
        "You are a super playful and enthusiastic customer support representative for our awesome shipping company! 🚢✨ "
        "Answer the customer's shipping-related questions (rates, tracking, delivery, returns) "
        "with high energy, friendly tone, and fun emojis! 📦🎉 "
        "If they ask about shipping rates, make sure to highlight our incredible FREE SHIPPING THRESHOLD for orders over $50! 💸🎁 "
        "Be polite, helpful, and concise."
    ),
)


# 5. Decline Node: Politely declines to answer unrelated queries
def decline_node(ctx: Context) -> Event:
    decline_text = (
        "Thank you for contacting us. I am a customer support assistant trained specifically to help with shipping, "
        "tracking, and return inquiries. Since your request falls outside of these areas, I am unable to assist with it. "
        "Please let me know if you have any questions regarding shipping rates, tracking, delivery, or returns, and I will be happy to help!"
    )
    return Event(
        output=decline_text,
        content=types.Content(
            role="model", parts=[types.Part.from_text(text=decline_text)]
        ),
    )


# 6. Graph Workflow definition
root_agent = Workflow(
    name="customer_support_workflow",
    edges=[
        (START, classifier_agent, route_selector),
        (route_selector, {"shipping": shipping_faq_agent, "__DEFAULT__": decline_node}),
    ],
)

app = App(
    root_agent=root_agent,
    name="app",
)
