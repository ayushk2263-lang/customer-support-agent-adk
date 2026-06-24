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

from app.agent import route_selector


def test_route_selector_none() -> None:
    event = route_selector(None)
    assert event.actions.route == "decline"


def test_route_selector_shipping() -> None:
    event = route_selector({"is_shipping_related": True})
    assert event.actions.route == "shipping"


def test_route_selector_unrelated() -> None:
    event = route_selector({"is_shipping_related": False})
    assert event.actions.route == "decline"
