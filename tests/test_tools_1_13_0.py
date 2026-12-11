"""Exercise 1.13.0 and the pinned master snapshot with simulated providers."""

from pathlib import Path
from unittest.mock import patch

import pytest
import yaml
from homeassistant.helpers import llm
from test_tools_for_assist import (
    QUERIES,
    assert_query_contract,
    call_service,
    mock_http,
)

from scripts.fetch_tools_upstream import MASTER_SNAPSHOT

pytestmark = pytest.mark.tools_upstream
ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(params=["1.13.0"])
def release_version(request):
    return request.param


@pytest.mark.parametrize("case", QUERIES[3:-1], ids=[case[1] for case in QUERIES[3:-1]])
async def test_current_original_query_methods(
    hass, bridge_entry, admin_context, release_source, case
):
    await assert_query_contract(hass, bridge_entry, admin_context, release_source, case)


async def test_quart_conversion_through_original_unit_converter(
    hass, gateway_entry, admin_context, release_apis, release_source
):
    const = release_source("const")
    api = release_apis.BasicUtilitiesAPI(
        hass, {const.CONF_UNIT_CONVERTER_ENABLED: True}, const.BASIC_UTILITIES_API_NAME
    )
    hass.config_entries.async_update_entry(
        gateway_entry,
        options={
            **gateway_entry.options,
            "allowed_tools": "basic_utilities/unit_convert",
        },
    )
    stop = llm.async_register_api(hass, api)
    try:
        response = await call_service(
            hass,
            "call_tool",
            admin_context,
            {
                "api_id": api.id,
                "tool_name": "unit_convert",
                "tool_args": {"amount": "1/2", "from_unit": "quart", "to_unit": "ml"},
            },
        )
    finally:
        stop()
    assert response["success"] is True
    assert response["result"] == {"value": 473.1765}


@pytest.mark.parametrize(
    ("module_name", "provider", "http_payload"),
    [
        (
            "brave_web_search",
            "BRAVE",
            {
                "web": {
                    "results": [
                        {
                            "title": "Library",
                            "description": "Open daily",
                            "url": "https://example.invalid/library",
                        },
                        {"title": "Other match", "description": "No source link"},
                    ]
                }
            },
        ),
        (
            "searxng_search",
            "SEARXNG",
            {
                "results": [
                    {
                        "title": "Library",
                        "content": "Open daily",
                        "url": "https://example.invalid/library",
                    },
                    {"title": "Other match", "content": "No source link"},
                ]
            },
        ),
    ],
)
async def test_sources_are_preserved_when_present(
    hass,
    gateway_entry,
    admin_context,
    release_apis,
    release_source,
    module_name,
    provider,
    http_payload,
):
    const = release_source("const")
    api = release_apis.SearchAPI(
        hass,
        {
            const.CONF_SEARCH_PROVIDER: getattr(
                const, f"CONF_SEARCH_PROVIDER_{provider}"
            ),
            const.CONF_PROVIDER_API_KEYS: {const.PROVIDER_BRAVE: "simulated-key"},
            const.CONF_SEARXNG_URL: "https://example.invalid/search",
        },
        const.SEARCH_API_NAME,
    )
    module = release_source(module_name)
    session = mock_http([http_payload])
    stop = llm.async_register_api(hass, api)
    try:
        with patch.object(module, "async_get_clientsession", return_value=session):
            response = await call_service(
                hass,
                "call_tool",
                admin_context,
                {
                    "api_id": api.id,
                    "tool_name": "search_web",
                    "tool_args": {"query": "library"},
                },
            )
    finally:
        stop()
    assert response["success"] is True
    assert response["result"]["results"] == [
        {
            "title": "Library",
            "content": "Open daily",
            "url": "https://example.invalid/library",
        },
        {"title": "Other match", "content": "No source link", "url": None},
    ]
    session.get.assert_called_once()


@pytest.mark.parametrize(
    "release_version,expected_order",
    [("1.13.0", [0, 1, 2]), (MASTER_SNAPSHOT, [3, 4, 2])],
    indirect=["release_version"],
)
async def test_searxng_preserves_native_order_after_provider_result_limit(
    hass, gateway_entry, admin_context, release_apis, release_source, expected_order
):
    const = release_source("const")
    api = release_apis.SearchAPI(
        hass,
        {
            const.CONF_SEARCH_PROVIDER: const.CONF_SEARCH_PROVIDER_SEARXNG,
            const.CONF_SEARXNG_URL: "https://example.invalid/search",
            const.CONF_SEARXNG_NUM_RESULTS: 3,
        },
        const.SEARCH_API_NAME,
    )
    rows = [
        {
            "title": f"Source {index}",
            "content": "Excerpt",
            "url": f"https://example.invalid/{index}",
        }
        for index in range(5)
    ]
    rows[1]["score"] = None
    rows[2]["score"] = 0.5
    rows[3]["score"] = rows[4]["score"] = 1.0
    session = mock_http([{"results": rows}])
    module = release_source("searxng_search")
    stop = llm.async_register_api(hass, api)
    try:
        with patch.object(module, "async_get_clientsession", return_value=session):
            response = await call_service(
                hass,
                "call_tool",
                admin_context,
                {
                    "api_id": api.id,
                    "tool_name": "search_web",
                    "tool_args": {"query": "library"},
                },
            )
    finally:
        stop()
    session.get.assert_called_once()
    assert response["success"] is True
    assert response["result"]["results"] == [
        {field: rows[index][field] for field in ("title", "content", "url")}
        for index in expected_order
    ]


@pytest.mark.upstream
@pytest.mark.parametrize("release_version", [MASTER_SNAPSHOT], indirect=True)
@pytest.mark.parametrize("key", ["", "simulated-key"])
async def test_keenable_runs_through_the_query_only_function(
    hass,
    gateway_entry,
    admin_context,
    release_apis,
    release_source,
    upstream_script_function,
    key,
):
    const = release_source("const")
    module = release_source("keenable_search")
    api = release_apis.SearchAPI(
        hass,
        {
            const.CONF_SEARCH_PROVIDER: const.CONF_SEARCH_PROVIDER_KEENABLE,
            const.CONF_PROVIDER_API_KEYS: {const.PROVIDER_KEENABLE: key},
        },
        const.SEARCH_API_NAME,
    )
    session = mock_http(
        [
            {
                "results": [
                    {
                        "title": "Library",
                        "snippet": "<b>Open daily</b>",
                        "url": "https://example.invalid/library",
                    }
                ]
            }
        ]
    )
    example = yaml.safe_load((ROOT / "examples/eoaic2_search_web.yaml").read_text())[0]
    context = llm.LLMContext(
        platform="extended_openai_conversation",
        context=admin_context,
        language="en",
        assistant="conversation",
        device_id=None,
    )
    query = "library & café"
    request = {
        "api_id": api.id,
        "tool_name": "search_web",
        "tool_args": {"query": query},
    }
    stop = llm.async_register_api(hass, api)
    try:
        with patch.object(module, "async_get_clientsession", return_value=session):
            catalog = await call_service(hass, "list_tools", admin_context)
            tool = catalog["tools"][0]
            assert (
                tool["name"] == "search_web" and tool["read_only_basis"] == "annotation"
            )
            assert set(tool["parameters"]["properties"]) == {"query"}
            denied = await call_service(hass, "call_tool", None, request)
            assert denied["error_code"] == "permission_denied"
            saved_options = dict(gateway_entry.options)
            hass.config_entries.async_update_entry(
                gateway_entry,
                options={**saved_options, "allowed_tools": "llm_intents/find_places"},
            )
            unlisted = await call_service(hass, "call_tool", admin_context, request)
            assert unlisted["error_code"] == "tool_not_allowed"
            hass.config_entries.async_update_entry(gateway_entry, options=saved_options)
            unsupported = {
                **request,
                "tool_args": {"query": query, "freshness": "Today"},
            }
            invalid = await call_service(hass, "call_tool", admin_context, unsupported)
            assert invalid["error_code"] == "invalid_args"
            session.post.assert_not_called()
            result = await upstream_script_function.execute(
                hass,
                upstream_script_function.validate_schema(example["function"]),
                {"query": query},
                context,
                [],
            )
    finally:
        stop()
    assert result["success"] is True
    assert result["result"]["results"] == [
        {
            "title": "Library",
            "content": "Open daily",
            "url": "https://example.invalid/library",
        }
    ]
    session.post.assert_called_once()
    endpoint = module.KEENABLE_KEYED_URL if key else module.KEENABLE_PUBLIC_URL
    assert session.post.call_args.args == (endpoint,)
    assert session.post.call_args.kwargs["json"] == {"query": query, "max_results": 5}
    if key:
        assert session.post.call_args.kwargs["headers"]["X-API-Key"] == key
        assert session.post.call_args.kwargs["allow_redirects"] is False
    else:
        assert "X-API-Key" not in session.post.call_args.kwargs["headers"]
