import os
import sys
import json
import asyncio
from datetime import datetime
import yaml
from dotenv import load_dotenv

# Load env variables
load_dotenv()

# Set up python path so we can import app
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from google.adk.runners import InMemoryRunner
from google.genai import Client, types
from app.agent import app

async def retry_async(coro_func, *args, max_retries=5, initial_delay=15, **kwargs):
    delay = initial_delay
    for attempt in range(max_retries):
        try:
            return await coro_func(*args, **kwargs)
        except Exception as e:
            error_str = str(e)
            if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str or "Quota exceeded" in error_str:
                print(f"  [Rate Limit Hit] Retrying in {delay}s (attempt {attempt + 1}/{max_retries})...")
                await asyncio.sleep(delay)
                delay = min(delay * 2, 60)  # Exponential backoff up to 60s
            else:
                raise e
    # Final attempt
    return await coro_func(*args, **kwargs)

async def run_agent_case(runner, prompt_text):
    session = await runner.session_service.create_session(
        app_name="app", user_id="eval_user"
    )
    
    trace_data = [{"role": "user", "parts": [{"text": prompt_text}]}]
    final_response = ""
    
    async for event in runner.run_async(
        user_id="eval_user",
        session_id=session.id,
        new_message=types.Content(role="user", parts=[types.Part.from_text(text=prompt_text)]),
    ):
        event_dict = {}
        if event.output:
            event_dict["output"] = event.output
            final_response = event.output
        if event.content:
            parts = []
            if event.content.parts:
                for part in event.content.parts:
                    if part.text:
                        parts.append({"text": part.text})
                        final_response = part.text
                    elif part.function_call:
                        parts.append({"function_call": {"name": part.function_call.name, "args": part.function_call.args}})
                    elif part.function_response:
                        parts.append({"function_response": {"name": part.function_response.name, "response": part.function_response.response}})
            event_dict["content"] = {"role": event.content.role, "parts": parts}
        trace_data.append(event_dict)
        
    return final_response, trace_data

async def evaluate_response(client, prompt_text, response_text, trace_data, prompt_template):
    # Format the prompt template safely by using .replace instead of .format
    eval_prompt = (prompt_template
                   .replace("{prompt}", prompt_text)
                   .replace("{response}", response_text)
                   .replace("{agent_data}", json.dumps(trace_data, indent=2)))
    
    # Call Gemini to grade
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=eval_prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
        )
    )
    
    # Clean response text if it has markdown formatting
    text = response.text.strip()
    if text.startswith("```json"):
        text = text[7:]
    if text.endswith("```"):
        text = text[:-3]
    text = text.strip()
    
    result = json.loads(text)
    return int(result.get("score", 3)), result.get("explanation", "")

async def main():
    # Load dataset
    dataset_path = os.path.join(os.path.dirname(__file__), "datasets/customer-support-dataset.json")
    with open(dataset_path, "r", encoding="utf-8") as f:
        dataset = json.load(f)
        
    # Load eval config
    config_path = os.path.join(os.path.dirname(__file__), "eval_config.yaml")
    with open(config_path, "r", encoding="utf-8") as f:
        eval_config = yaml.safe_load(f)
        
    # Get custom response quality prompt template
    prompt_template = ""
    for metric in eval_config.get("custom_metrics", []):
        if metric.get("name") == "custom_response_quality":
            prompt_template = metric.get("prompt_template")
            break
            
    if not prompt_template:
        print("Error: custom_response_quality metric not found in config")
        sys.exit(1)
        
    print("Initializing ADK agent runner...")
    runner = InMemoryRunner(app=app)
    
    print("Initializing Gemini API Client...")
    client = Client()
    
    results = []
    total_score = 0
    
    print("\nRunning Agent Inference and Evaluation...")
    # Initial sleep to clear any temporary rate limiting
    print("[Pacing] Sleeping for 20s before starting...")
    await asyncio.sleep(20)

    for i, case in enumerate(dataset.get("eval_cases", [])):
        case_id = case.get("eval_case_id")
        prompt_parts = case.get("prompt", {}).get("parts", [])
        prompt_text = prompt_parts[0].get("text", "") if prompt_parts else ""
        
        # Pacing sleep to prevent hitting rate limits
        if i > 0:
            print("  [Pacing] Sleeping for 25s...")
            await asyncio.sleep(25)
            
        print(f"- Running case: {case_id} ({prompt_text})")
        response_text, trace_data = await retry_async(run_agent_case, runner, prompt_text)
        
        print("  [Pacing] Sleeping for 25s...")
        await asyncio.sleep(25)
        
        print(f"  Grading response...")
        score, explanation = await retry_async(evaluate_response, client, prompt_text, response_text, trace_data, prompt_template)
        
        results.append({
            "eval_case_id": case_id,
            "prompt": prompt_text,
            "response": response_text,
            "score": score,
            "explanation": explanation
        })
        total_score += score
        print(f"  Score: {score}/5")
        
    avg_score = total_score / len(results) if results else 0
    print(f"\nEvaluation Complete! Average Score: {avg_score:.2f}/5.00")
    
    # Save results
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    results_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../artifacts/grade_results"))
    os.makedirs(results_dir, exist_ok=True)
    
    results_data = {
        "summary": {
            "average_score": avg_score,
            "total_cases": len(results),
            "timestamp": timestamp
        },
        "results": results
    }
    
    # Save JSON in workspace artifacts
    json_path = os.path.join(results_dir, f"results_{timestamp}.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(results_data, f, indent=2)
    print(f"Saved results JSON to: {json_path}")
    
    # Also save HTML in workspace artifacts
    html_path = os.path.join(results_dir, f"results_{timestamp}.html")
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Evaluation Results - {timestamp}</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; line-height: 1.6; color: #333; }}
                h1 {{ color: #2c3e50; }}
                .summary {{ background: #f8f9fa; padding: 15px; border-radius: 5px; border-left: 5px solid #2980b9; margin-bottom: 20px; }}
                table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
                th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; vertical-align: top; }}
                th {{ background-color: #2980b9; color: white; }}
                tr:nth-child(even) {{ background-color: #f2f2f2; }}
                .score {{ font-weight: bold; color: #27ae60; font-size: 1.1em; }}
                .score-low {{ color: #c0392b; }}
            </style>
        </head>
        <body>
            <h1>Evaluation Report</h1>
            <div class="summary">
                <p><strong>Timestamp:</strong> {timestamp}</p>
                <p><strong>Average Score:</strong> <span class="score">{avg_score:.2f} / 5.00</span></p>
                <p><strong>Total Cases:</strong> {len(results)}</p>
            </div>
            <table>
                <tr>
                    <th>Case ID</th>
                    <th>User Prompt</th>
                    <th>Agent Response</th>
                    <th>Score</th>
                    <th>Explanation</th>
                </tr>
        """)
        for r in results:
            score_class = "score-low" if r["score"] < 4 else "score"
            f.write(f"""
                <tr>
                    <td>{r["eval_case_id"]}</td>
                    <td>{r["prompt"]}</td>
                    <td>{r["response"]}</td>
                    <td><span class="{score_class}">{r["score"]}/5</span></td>
                    <td>{r["explanation"]}</td>
                </tr>
            """)
        f.write("""
            </table>
        </body>
        </html>
        """)
    print(f"Saved results HTML to: {html_path}")
    
    # Mirror to brain artifacts
    brain_dir = "C:/Users/ayush_6ot02l6/.gemini/antigravity-ide/brain/7ed06c91-534a-49e8-bc98-082a037fcadb/artifacts/grade_results"
    try:
        os.makedirs(brain_dir, exist_ok=True)
        brain_json = os.path.join(brain_dir, f"results_{timestamp}.json")
        with open(brain_json, "w", encoding="utf-8") as f:
            json.dump(results_data, f, indent=2)
        brain_html = os.path.join(brain_dir, f"results_{timestamp}.html")
        with open(brain_html, "w", encoding="utf-8") as f:
            f.write(open(html_path, "r", encoding="utf-8").read())
        print(f"Successfully mirrored results to brain artifacts.")
    except Exception as e:
        print(f"Note: Could not mirror to brain artifacts directly: {e}")

if __name__ == "__main__":
    asyncio.run(main())
