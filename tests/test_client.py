from typing import Any, Dict, List
from unittest.mock import Mock, patch

import httpx
import pytest
import requests

from inference_gateway.client import (
    InferenceGatewayAPIError,
    InferenceGatewayClient,
    InferenceGatewayError,
    InferenceGatewayValidationError,
)
from inference_gateway.models import (
    ChatCompletionStreamResponseDelta,
    CreateChatCompletionRequest,
    CreateChatCompletionResponse,
    CreateChatCompletionStreamResponse,
    CreateTranscriptionResponseJson,
    Decision,
    ImagesResponse,
    ListModelsResponse,
    Message,
    MessageRole,
    MessagesResponse,
    MessagesStreamEvent,
    MessagesTool,
    Modality,
    Model,
    Provider,
    Response,
    ResponseStreamEvent,
    ResponseTool,
    SSEvent,
)


@pytest.fixture
def client():
    """Create a test client instance"""
    return InferenceGatewayClient("http://test-api/v1")


@pytest.fixture
def mock_response():
    """Create a mock response"""
    mock = Mock()
    mock.status_code = 200
    mock.json.return_value = {
        "provider": "openai",
        "object": "list",
        "data": [
            {
                "id": "gpt-4",
                "object": "model",
                "created": 1687882410,
                "owned_by": "openai",
                "served_by": "openai",
            }
        ],
    }
    mock.headers = {"content-type": "application/json"}
    mock.raise_for_status.return_value = None
    return mock


@pytest.fixture
def test_params():
    """Fixture providing test parameters"""
    return {
        "api_url": "http://test-api/v1",
        "provider": "openai",
        "model": "gpt-4",
        "message": Message(role="user", content="Hello"),
    }


def test_client_initialization():
    """Test client initialization with and without token"""
    client = InferenceGatewayClient("http://test-api/v1")
    assert client.base_url == "http://test-api/v1"
    assert "Authorization" not in client.session.headers

    client_with_token = InferenceGatewayClient("http://test-api/v1", token="test-token")
    assert "Authorization" in client_with_token.session.headers
    assert client_with_token.session.headers["Authorization"] == "Bearer test-token"


def test_close_closes_http_backends():
    """close() releases the underlying HTTP client on both backends (#134)."""
    requests_client = InferenceGatewayClient("http://test-api/v1")
    with patch.object(requests_client.session, "close") as mock_close:
        requests_client.close()
        mock_close.assert_called_once()

    httpx_client = InferenceGatewayClient("http://test-api/v1", use_httpx=True)
    with patch.object(httpx_client.client, "close") as mock_close:
        httpx_client.close()
        mock_close.assert_called_once()


@patch("requests.Session.request")
def test_list_models(mock_request, client, mock_response):
    """Test listing available models"""
    mock_request.return_value = mock_response
    response = client.list_models()

    mock_request.assert_called_once_with(
        "GET", "http://test-api/v1/models", params={}, timeout=30.0
    )
    assert isinstance(response, ListModelsResponse)
    assert response.provider.root == "openai"
    assert response.object == "list"
    assert len(response.data) == 1
    assert response.data[0].id == "gpt-4"


@patch("requests.Session.request")
def test_list_models_with_provider(mock_request, client):
    """Test listing models with provider filter"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "provider": "openai",
        "object": "list",
        "data": [
            {
                "id": "gpt-4",
                "object": "model",
                "created": 1687882410,
                "owned_by": "openai",
                "served_by": "openai",
            },
            {
                "id": "gpt-3.5-turbo",
                "object": "model",
                "created": 1687882410,
                "owned_by": "openai",
                "served_by": "openai",
            },
        ],
    }
    mock_request.return_value = mock_response

    response = client.list_models("openai")

    mock_request.assert_called_once_with(
        "GET", "http://test-api/v1/models", params={"provider": "openai"}, timeout=30.0
    )
    assert isinstance(response, ListModelsResponse)
    assert response.provider.root == "openai"
    assert response.object == "list"
    assert len(response.data) == 2
    assert response.data[0].id == "gpt-4"
    assert response.data[1].id == "gpt-3.5-turbo"


@patch("requests.Session.request")
def test_list_models_with_modalities(mock_request, client):
    """Test listing models filtered by input and output modalities"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {"provider": "local", "object": "list", "data": []}
    mock_request.return_value = mock_response

    client.list_models(
        provider="local", input_modalities=[Modality("audio")], output_modalities=["text"]
    )

    mock_request.assert_called_once_with(
        "GET",
        "http://test-api/v1/models",
        params={"provider": "local", "input_modalities": "audio", "output_modalities": "text"},
        timeout=30.0,
    )


@patch("requests.Session.request")
def test_list_models_error(mock_request, client):
    """Test error handling when listing models"""
    mock_request.side_effect = requests.exceptions.HTTPError("Provider not found")

    with pytest.raises(InferenceGatewayError, match="Request failed"):
        client.list_models("ollama")

    mock_request.assert_called_once_with(
        "GET", "http://test-api/v1/models", params={"provider": "ollama"}, timeout=30.0
    )


@patch("requests.Session.request")
def test_create_chat_completion(mock_request, client):
    """Test chat completion"""
    messages = [
        Message(role="system", content="You are a helpful assistant"),
        Message(role="user", content="Hello!"),
    ]

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "id": "chatcmpl-123",
        "object": "chat.completion",
        "created": 1677652288,
        "model": "gpt-4",
        "choices": [
            {
                "index": 0,
                "message": {"role": "assistant", "content": "Hello! How can I help you today?"},
                "finish_reason": "stop",
            }
        ],
        "usage": {"prompt_tokens": 20, "completion_tokens": 10, "total_tokens": 30},
    }
    mock_request.return_value = mock_response

    response = client.create_chat_completion("gpt-4", messages, "openai")

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/chat/completions",
        params={"provider": "openai"},
        json={
            "model": "gpt-4",
            "messages": [
                {"role": "system", "content": "You are a helpful assistant"},
                {"role": "user", "content": "Hello!"},
            ],
            "stream": False,
        },
        timeout=30.0,
    )
    assert isinstance(response, CreateChatCompletionResponse)
    assert response.id == "chatcmpl-123"


def _chat_completion_mock_response():
    """Build a minimal valid chat completion mock response."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "id": "chatcmpl-123",
        "object": "chat.completion",
        "created": 1677652288,
        "model": "gpt-4",
        "choices": [
            {
                "index": 0,
                "message": {"role": "assistant", "content": "Hi!"},
                "finish_reason": "stop",
            }
        ],
        "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
    }
    return mock_response


@patch("requests.Session.request")
def test_create_chat_completion_omits_unset_defaults(mock_request, client):
    """Regression guard for schemas#71.

    The regenerated ``CreateChatCompletionRequest`` gives many new fields
    non-None spec defaults (``temperature=1``, ``top_p=1``, ``n=1``,
    ``parallel_tool_calls=True`` ...). These must NOT be serialized into the
    request body unless the caller sets them explicitly - otherwise every
    request would carry unsolicited parameters to every provider.
    """
    mock_request.return_value = _chat_completion_mock_response()

    client.create_chat_completion("gpt-4", [Message(role="user", content="Hello!")])

    sent_json = mock_request.call_args.kwargs["json"]
    assert sent_json == {
        "model": "gpt-4",
        "messages": [{"role": "user", "content": "Hello!"}],
        "stream": False,
    }
    for leaked in (
        "temperature",
        "top_p",
        "n",
        "frequency_penalty",
        "presence_penalty",
        "logprobs",
        "parallel_tool_calls",
    ):
        assert leaked not in sent_json


@patch("requests.Session.request")
def test_create_chat_completion_forwards_new_fields(mock_request, client):
    """The new OpenAI-compatible request fields are forwarded when provided."""
    mock_request.return_value = _chat_completion_mock_response()

    client.create_chat_completion(
        "gpt-4",
        [Message(role="user", content="Hello!")],
        temperature=0.2,
        top_p=0.9,
        frequency_penalty=0.5,
        presence_penalty=-0.5,
        seed=42,
        stop=["\n", "END"],
        response_format={"type": "json_object"},
        tool_choice="auto",
        reasoning_effort="high",
        logit_bias={"50256": -100},
        user="user-123",
        max_completion_tokens=256,
    )

    sent_json = mock_request.call_args.kwargs["json"]
    assert sent_json["temperature"] == 0.2
    assert sent_json["top_p"] == 0.9
    assert sent_json["frequency_penalty"] == 0.5
    assert sent_json["presence_penalty"] == -0.5
    assert sent_json["seed"] == 42
    assert sent_json["stop"] == ["\n", "END"]
    assert sent_json["response_format"] == {"type": "json_object"}
    assert sent_json["tool_choice"] == "auto"
    assert sent_json["reasoning_effort"] == "high"
    assert sent_json["logit_bias"] == {"50256": -100}
    assert sent_json["user"] == "user-123"
    assert sent_json["max_completion_tokens"] == 256


@patch("requests.Session.request")
def test_health_check(mock_request):
    """Test health check endpoint"""
    health_client = InferenceGatewayClient("http://test-api")

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_request.return_value = mock_response

    assert health_client.health_check() is True
    mock_request.assert_called_once_with("GET", "http://test-api/health", timeout=30.0)

    mock_response.status_code = 500
    mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError("Server error")
    assert health_client.health_check() is False


@patch("requests.Session.request")
def test_health_check_with_v1_base_url(mock_request):
    """Health check targets the root route even when base_url ends in /v1"""
    health_client = InferenceGatewayClient("http://test-api/v1")

    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_request.return_value = mock_response

    assert health_client.health_check() is True
    mock_request.assert_called_once_with("GET", "http://test-api/health", timeout=30.0)


def test_message_model():
    """Test Message model creation and serialization"""
    message = Message(role="user", content="Hello!")
    assert message.role.root == "user"
    assert message.content.root == "Hello!"

    message_dict = message.model_dump()
    assert message_dict["role"] == "user"
    assert message_dict["content"] == "Hello!"


def test_provider_values():
    """Test Provider values"""
    provider = Provider("openai")
    assert provider.root == "openai"

    provider = Provider("llamacpp")
    assert provider.root == "llamacpp"

    provider = Provider("zai")
    assert provider.root == "zai"

    with pytest.raises(ValueError):
        Provider("invalid_provider")


def test_message_role_values():
    """Test MessageRole values"""
    role = MessageRole("system")
    assert role.root == "system"

    role = MessageRole("user")
    assert role.root == "user"

    role = MessageRole("assistant")
    assert role.root == "assistant"

    with pytest.raises(ValueError):
        MessageRole("invalid_role")


@patch("requests.Session.request")
def test_create_chat_completion_stream(mock_request, client):
    """Test streaming chat completion in SSEvent format"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None

    mock_response.iter_lines.return_value = [
        b"event: message-start",
        b'data: {"role":"assistant"}',
        b"",
        b"event: content-delta",
        b'data: {"content":"Hello"}',
        b"",
        b"event: content-delta",
        b'data: {"content":" world!"}',
        b"",
        b"event: message-end",
        b'data: {"content":""}',
        b"",
    ]

    mock_request.return_value = mock_response

    messages = [Message(role="user", content="What's up?")]
    chunks = list(
        client.create_chat_completion_stream(model="gpt-4", messages=messages, provider="openai")
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/chat/completions",
        data=None,
        json={
            "model": "gpt-4",
            "messages": [{"role": "user", "content": "What's up?"}],
            "stream": True,
        },
        params={"provider": "openai"},
        stream=True,
        timeout=30.0,
    )

    assert len(chunks) == 4
    assert chunks[0].event == "message-start"
    assert chunks[0].data == '{"role":"assistant"}'
    assert chunks[1].event == "content-delta"
    assert chunks[1].data == '{"content":"Hello"}'
    assert chunks[2].event == "content-delta"
    assert chunks[2].data == '{"content":" world!"}'
    assert chunks[3].event == "message-end"
    assert chunks[3].data == '{"content":""}'


@patch("requests.Session.request")
def test_create_chat_completion_stream_openai_format(mock_request, client):
    """Test streaming chat completion with OpenAI-compatible data format"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None

    mock_response.iter_lines.return_value = [
        b'data: {"choices":[{"delta":{"role":"assistant"}}],"model":"gpt-4"}',
        b'data: {"choices":[{"delta":{"content":"Hello"}}],"model":"gpt-4"}',
        b'data: {"choices":[{"delta":{"content":" world!"}}],"model":"gpt-4"}',
        b"data: [DONE]",
    ]

    mock_request.return_value = mock_response

    messages = [Message(role="user", content="What's up?")]
    chunks = list(
        client.create_chat_completion_stream(model="gpt-4", messages=messages, provider="openai")
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/chat/completions",
        data=None,
        json={
            "model": "gpt-4",
            "messages": [{"role": "user", "content": "What's up?"}],
            "stream": True,
        },
        params={"provider": "openai"},
        stream=True,
        timeout=30.0,
    )

    assert len(chunks) == 3

    for chunk in chunks:
        assert isinstance(chunk, SSEvent)
        assert chunk.event == "content-delta"

    import json

    chunk_0_data = json.loads(chunks[0].data)
    assert chunk_0_data["choices"][0]["delta"]["role"] == "assistant"

    chunk_1_data = json.loads(chunks[1].data)
    assert chunk_1_data["choices"][0]["delta"]["content"] == "Hello"

    chunk_2_data = json.loads(chunks[2].data)
    assert chunk_2_data["choices"][0]["delta"]["content"] == " world!"


@patch("requests.Session.request")
def test_create_chat_completion_stream_bare_json_line(mock_request, client):
    """Test that a stream line without an SSE prefix is yielded as a content-delta"""
    import json

    payload = {"choices": [{"delta": {"content": "Héllo"}}], "model": "gpt-4"}
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.iter_lines.return_value = [json.dumps(payload, ensure_ascii=False).encode()]
    mock_request.return_value = mock_response

    messages = [Message(role="user", content="What's up?")]
    chunks = list(
        client.create_chat_completion_stream(model="gpt-4", messages=messages, provider="openai")
    )

    assert len(chunks) == 1
    assert chunks[0].event == "content-delta"
    assert json.loads(chunks[0].data) == payload


def test_stream_response_delta_allows_missing_content():
    """The first streaming chunk's delta carries only ``role``, so ``content`` is optional."""
    delta = ChatCompletionStreamResponseDelta.model_validate({"role": "assistant"})

    assert delta.content is None
    assert delta.role.root == "assistant"


@pytest.mark.parametrize(
    "choice",
    [
        {"index": 0, "delta": {"content": "Hi"}, "finish_reason": None, "logprobs": None},
        {"index": 0, "delta": {"content": None, "refusal": None}},
        {"index": 0, "delta": {}, "finish_reason": "stop"},
    ],
    ids=["null_finish_reason_no_role", "null_content_and_refusal", "empty_final_delta"],
)
def test_stream_response_parses_standard_openai_chunks(choice: Dict[str, Any]):
    """Standard OpenAI stream chunks validate against ``CreateChatCompletionStreamResponse``."""
    chunk = CreateChatCompletionStreamResponse.model_validate(
        {
            "id": "chatcmpl-123",
            "object": "chat.completion.chunk",
            "created": 1694268190,
            "model": "gpt-4o",
            "choices": [choice],
        }
    )

    finish_reason = chunk.choices[0].finish_reason
    assert chunk.choices[0].delta.role is None
    assert (finish_reason.root if finish_reason else None) == choice.get("finish_reason")


@pytest.mark.parametrize(
    "error_scenario",
    [
        {
            "status_code": 500,
            "error": requests.exceptions.ConnectionError("Connection refused"),
            "expected_match": "Request failed",
        },
        {
            "status_code": 401,
            "error": requests.exceptions.HTTPError("Unauthorized"),
            "expected_match": "Request failed",
        },
        {
            "status_code": 400,
            "error": requests.exceptions.HTTPError("Invalid model"),
            "expected_match": "Request failed",
        },
    ],
)
@patch("requests.Session.request")
def test_create_chat_completion_stream_error(mock_request, client, test_params, error_scenario):
    """Test error handling during streaming for various scenarios"""
    mock_response = Mock()
    mock_response.status_code = error_scenario["status_code"]

    if "error" in error_scenario:
        mock_response.raise_for_status.side_effect = error_scenario["error"]

    if "iter_lines" in error_scenario:
        mock_response.iter_lines.return_value = error_scenario["iter_lines"]

    mock_request.return_value = mock_response

    with pytest.raises(InferenceGatewayError, match=error_scenario["expected_match"]):
        list(
            client.create_chat_completion_stream(
                model=test_params["model"],
                messages=[test_params["message"]],
                provider=test_params["provider"],
            )
        )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/chat/completions",
        data=None,
        json={
            "model": test_params["model"],
            "messages": [test_params["message"].model_dump(exclude_none=True)],
            "stream": True,
        },
        params={"provider": test_params["provider"]},
        stream=True,
        timeout=30.0,
    )


_MSGS = [{"role": "user", "content": "Hi"}]


def _http_error_response(status_code: int, body: bytes) -> requests.Response:
    """Build a real requests.Response that raise_for_status() rejects.

    Mock() objects are always truthy, which hid issue #132: a real
    requests.Response is falsy for every 4xx/5xx because its __bool__
    returns self.ok.
    """
    response = requests.Response()
    response.status_code = status_code
    response._content = body
    response.headers["Content-Type"] = "application/json"
    response.url = "http://test-api/v1/chat/completions"
    return response


@patch("requests.Session.request")
def test_api_error_carries_status_and_body(mock_request, client):
    """Non-streaming (requests backend): status and parsed body reach the caller (#132)."""
    mock_request.return_value = _http_error_response(401, b'{"error":"Invalid token"}')

    with pytest.raises(InferenceGatewayAPIError) as exc_info:
        client.create_chat_completion("gpt-4", [Message(role="user", content="Hi")])

    assert exc_info.value.status_code == 401
    assert exc_info.value.response_data == {"error": "Invalid token"}


@patch("requests.Session.request")
def test_api_error_non_json_body_falls_back_to_empty_dict(mock_request, client):
    """A non-JSON error body yields response_data == {} without crashing (#132)."""
    mock_request.return_value = _http_error_response(502, b"Bad Gateway")

    with pytest.raises(InferenceGatewayAPIError) as exc_info:
        client.list_models()

    assert exc_info.value.status_code == 502
    assert exc_info.value.response_data == {}


@patch("requests.Session.request")
def test_stream_error_carries_status_and_body(mock_request, client):
    """Streaming (requests backend): status and parsed body reach the caller (#132)."""
    mock_request.return_value = _http_error_response(401, b'{"error":"Invalid token"}')
    messages = [Message(role="user", content="Hi")]

    for stream in [
        lambda: client.create_chat_completion_stream("gpt-4", messages),
        lambda: client.create_response_stream("gpt-4o", "Hi"),
        lambda: client.create_message_stream("claude-sonnet-5", _MSGS, max_tokens=64),
    ]:
        with pytest.raises(InferenceGatewayAPIError) as exc_info:
            list(stream())
        assert exc_info.value.status_code == 401
        assert exc_info.value.response_data == {"error": "Invalid token"}


@patch("requests.Session.request")
def test_stream_connection_failure_raises_gateway_error(mock_request, client):
    """Streaming connection failures surface as InferenceGatewayError, not raw requests (#132)."""
    mock_request.side_effect = requests.exceptions.ConnectionError("Connection refused")
    messages = [Message(role="user", content="Hi")]

    for stream in [
        lambda: client.create_chat_completion_stream("gpt-4", messages),
        lambda: client.create_response_stream("gpt-4o", "Hi"),
        lambda: client.create_message_stream("claude-sonnet-5", _MSGS, max_tokens=64),
    ]:
        with pytest.raises(InferenceGatewayError) as exc_info:
            list(stream())
        assert not isinstance(exc_info.value, InferenceGatewayAPIError)
        assert "Request failed" in str(exc_info.value)


def test_stream_error_httpx_backend_carries_status_and_body():
    """Streaming (httpx backend): status and parsed body reach the caller (#132)."""
    client = InferenceGatewayClient("http://test-api/v1", use_httpx=True)
    messages = [Message(role="user", content="Hi")]

    mock_response = Mock()
    mock_response.status_code = 401
    mock_response.json.return_value = {"error": "Invalid token"}
    mock_response.content = b'{"error":"Invalid token"}'
    mock_response.raise_for_status.side_effect = httpx.HTTPStatusError(
        "Client error '401 Unauthorized'", request=Mock(), response=mock_response
    )

    with patch("httpx.Client.stream") as mock_stream:
        mock_stream.return_value.__enter__.return_value = mock_response
        with pytest.raises(InferenceGatewayAPIError) as exc_info:
            list(client.create_chat_completion_stream("gpt-4", messages))

    assert exc_info.value.status_code == 401
    assert exc_info.value.response_data == {"error": "Invalid token"}


def test_stream_connection_failure_httpx_backend():
    """Streaming connection failures surface as InferenceGatewayError, not raw httpx (#132)."""
    client = InferenceGatewayClient("http://test-api/v1", use_httpx=True)
    messages = [Message(role="user", content="Hi")]
    connect_error = httpx.ConnectError("Connection refused")

    with patch.object(client.client, "stream", side_effect=connect_error):
        for stream in [
            lambda: client.create_chat_completion_stream("gpt-4", messages),
            lambda: client.create_response_stream("gpt-4o", "Hi"),
            lambda: client.create_message_stream("claude-sonnet-5", _MSGS, max_tokens=64),
        ]:
            with pytest.raises(InferenceGatewayError) as exc_info:
                list(stream())
            assert not isinstance(exc_info.value, InferenceGatewayAPIError)
            assert "Request failed" in str(exc_info.value)


@patch("requests.Session.request")
def test_proxy_request(mock_request):
    """Test proxy request to provider"""
    proxy_client = InferenceGatewayClient("http://test-api")

    mock_resp = Mock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {"response": "test"}
    mock_resp.raise_for_status.return_value = None
    mock_request.return_value = mock_resp

    response = proxy_client.proxy_request(
        provider="openai", path="completions", method="POST", json_data={"prompt": "Hello"}
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/proxy/openai/completions",
        json={"prompt": "Hello"},
        timeout=30.0,
    )

    assert response == {"response": "test"}


@patch("requests.Session.request")
def test_proxy_request_with_v1_base_url(mock_request):
    """Proxy requests target the root route even when base_url ends in /v1"""
    proxy_client = InferenceGatewayClient("http://test-api/v1")

    mock_resp = Mock()
    mock_resp.status_code = 200
    mock_resp.json.return_value = {"data": []}
    mock_resp.raise_for_status.return_value = None
    mock_request.return_value = mock_resp

    response = proxy_client.proxy_request(provider="openai", path="/v1/models", method="GET")

    mock_request.assert_called_once_with(
        "GET", "http://test-api/proxy/openai/v1/models", timeout=30.0
    )
    assert response == {"data": []}


def test_exception_hierarchy():
    """Test exception hierarchy and error handling"""

    base_error = InferenceGatewayError("Base error")
    assert str(base_error) == "Base error"
    assert isinstance(base_error, Exception)

    api_error = InferenceGatewayAPIError("API error", status_code=400)
    assert str(api_error) == "API error"
    assert api_error.status_code == 400
    assert isinstance(api_error, InferenceGatewayError)

    validation_error = InferenceGatewayValidationError("Validation error")
    assert str(validation_error) == "Validation error"
    assert isinstance(validation_error, InferenceGatewayError)


def test_context_manager():
    """Test client as context manager"""
    with InferenceGatewayClient("http://test-api/v1") as client:
        assert client.base_url == "http://test-api/v1"
        assert client.session is not None


@patch("requests.Session.request")
def test_client_with_custom_timeout(mock_request):
    """Test client with custom timeout settings"""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = {
        "provider": "openai",
        "object": "list",
        "data": [
            {
                "id": "gpt-4",
                "object": "model",
                "created": 1687882410,
                "owned_by": "openai",
                "served_by": "openai",
            }
        ],
    }
    mock_request.return_value = mock_response

    client = InferenceGatewayClient("http://test-api/v1", timeout=30)
    client.list_models()

    mock_request.assert_called_once_with("GET", "http://test-api/v1/models", params={}, timeout=30)


def test_sse_event_parsing():
    """Test SSEvent model parsing"""
    event = SSEvent(event="content-delta", data='{"content": "Hello"}', retry=None)
    assert event.event == "content-delta"
    assert event.data == '{"content": "Hello"}'

    event_dict = event.model_dump()
    assert event_dict["event"] == "content-delta"
    assert event_dict["data"] == '{"content": "Hello"}'


def _response_mock(json_data):
    """Build a mock HTTP response for the Responses API."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.json.return_value = json_data
    return mock_response


@patch("requests.Session.request")
def test_create_response(mock_request, client):
    """Test the Responses API (POST /responses) with a plain text input."""
    mock_request.return_value = _response_mock(
        {
            "id": "resp-123",
            "object": "response",
            "created_at": 1677652288,
            "status": "completed",
            "model": "gpt-4o",
            "output": [
                {
                    "type": "message",
                    "id": "msg-1",
                    "role": "assistant",
                    "content": [{"type": "output_text", "text": "Hello!"}],
                }
            ],
            "usage": {"input_tokens": 5, "output_tokens": 3, "total_tokens": 8},
        }
    )

    response = client.create_response("gpt-4o", "Hello!", "openai")

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/responses",
        params={"provider": "openai"},
        json={"model": "gpt-4o", "input": "Hello!", "stream": False},
        timeout=30.0,
    )
    assert isinstance(response, Response)
    assert response.id == "resp-123"
    assert response.status.root == "completed"
    assert response.output[0].root.content[0].root.text == "Hello!"


@patch("requests.Session.request")
def test_create_response_omits_unset_defaults(mock_request, client):
    """Spec defaults (store=True, temperature=1, ...) must not leak into the body."""
    mock_request.return_value = _response_mock(
        {
            "id": "resp-1",
            "object": "response",
            "created_at": 1,
            "status": "completed",
            "model": "gpt-4o",
            "output": [],
        }
    )

    client.create_response("gpt-4o", "Hi")

    sent_json = mock_request.call_args.kwargs["json"]
    assert sent_json == {"model": "gpt-4o", "input": "Hi", "stream": False}
    for leaked in ("temperature", "top_p", "store", "background", "parallel_tool_calls"):
        assert leaked not in sent_json


@patch("requests.Session.request")
def test_create_response_with_input_items_and_tools(mock_request, client):
    """Structured input items and ResponseTool models serialize into the body."""
    mock_request.return_value = _response_mock(
        {
            "id": "resp-2",
            "object": "response",
            "created_at": 1,
            "status": "completed",
            "model": "gpt-4o",
            "output": [],
        }
    )

    tools = [ResponseTool(type="function", name="get_weather")]
    client.create_response(
        "gpt-4o",
        [{"role": "user", "content": "Hi"}],
        max_output_tokens=64,
        tools=tools,
    )

    sent_json = mock_request.call_args.kwargs["json"]
    assert sent_json["input"] == [{"role": "user", "content": "Hi"}]
    assert sent_json["max_output_tokens"] == 64
    assert sent_json["tools"] == [{"type": "function", "name": "get_weather", "strict": False}]


@patch("requests.Session.request")
def test_create_response_stream(mock_request, client):
    """Test streaming the Responses API as typed ResponseStreamEvent objects."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.iter_lines.return_value = [
        b"event: response.created",
        b'data: {"type":"response.created","sequence_number":0}',
        b"",
        b"event: response.output_text.delta",
        b'data: {"type":"response.output_text.delta","delta":"Hello"}',
        b"",
        b"event: response.completed",
        b'data: {"type":"response.completed"}',
        b"",
        b"data: [DONE]",
    ]
    mock_request.return_value = mock_response

    chunks = list(client.create_response_stream("gpt-4o", "Hi", "openai"))

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/responses",
        data=None,
        json={"model": "gpt-4o", "input": "Hi", "stream": True},
        params={"provider": "openai"},
        stream=True,
        timeout=30.0,
    )

    assert len(chunks) == 3
    assert all(isinstance(c, ResponseStreamEvent) for c in chunks)
    assert chunks[0].type == "response.created"
    assert chunks[0].sequence_number == 0
    assert chunks[1].type == "response.output_text.delta"
    assert chunks[1].delta == "Hello"
    assert chunks[2].type == "response.completed"


@patch("requests.Session.request")
def test_create_message(mock_request, client):
    """Test the Messages API (POST /messages) with a plain text message."""
    mock_request.return_value = _response_mock(
        {
            "id": "msg-123",
            "type": "message",
            "role": "assistant",
            "content": [{"type": "text", "text": "Hello!"}],
            "model": "claude-sonnet-5",
            "stop_reason": "end_turn",
            "usage": {"input_tokens": 5, "output_tokens": 3},
        }
    )

    response = client.create_message(
        "claude-sonnet-5",
        [{"role": "user", "content": "Hello!"}],
        max_tokens=1024,
        provider="anthropic",
        system="You are helpful.",
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/messages",
        params={"provider": "anthropic"},
        json={
            "model": "claude-sonnet-5",
            "max_tokens": 1024,
            "system": "You are helpful.",
            "messages": [{"role": "user", "content": "Hello!"}],
            "stream": False,
        },
        timeout=30.0,
    )
    assert isinstance(response, MessagesResponse)
    assert response.id == "msg-123"
    assert response.stop_reason == "end_turn"
    assert response.content[0].root.text == "Hello!"
    assert response.usage.input_tokens == 5


@patch("requests.Session.request")
def test_create_message_with_tools(mock_request, client):
    """MessagesTool models serialize into the request body."""
    mock_request.return_value = _response_mock(
        {
            "id": "msg-1",
            "type": "message",
            "role": "assistant",
            "content": [],
            "model": "claude-sonnet-5",
            "stop_reason": "tool_use",
            "usage": {"input_tokens": 1, "output_tokens": 1},
        }
    )

    tools = [MessagesTool(name="get_weather", input_schema={"type": "object"})]
    client.create_message(
        "claude-sonnet-5",
        [{"role": "user", "content": "Weather?"}],
        max_tokens=64,
        tools=tools,
    )

    sent_json = mock_request.call_args.kwargs["json"]
    assert sent_json["max_tokens"] == 64
    assert sent_json["tools"] == [{"name": "get_weather", "input_schema": {"type": "object"}}]


@patch("requests.Session.request")
def test_create_message_stream(mock_request, client):
    """Test streaming the Messages API as typed MessagesStreamEvent objects."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.iter_lines.return_value = [
        b"event: message_start",
        b'data: {"type":"message_start","message":{"id":"msg-1","type":"message",'
        b'"role":"assistant","content":[],"model":"claude-sonnet-5",'
        b'"stop_reason":null,"stop_sequence":null,'
        b'"usage":{"input_tokens":1,"output_tokens":0}}}',
        b"",
        b"event: content_block_delta",
        b'data: {"type":"content_block_delta","index":0,'
        b'"delta":{"type":"text_delta","text":"Hello"}}',
        b"",
        b"event: message_stop",
        b'data: {"type":"message_stop"}',
        b"",
        b"data: [DONE]",
    ]
    mock_request.return_value = mock_response

    chunks = list(
        client.create_message_stream(
            "claude-sonnet-5",
            [{"role": "user", "content": "Hi"}],
            max_tokens=1024,
            provider="anthropic",
        )
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/messages",
        data=None,
        json={
            "model": "claude-sonnet-5",
            "max_tokens": 1024,
            "messages": [{"role": "user", "content": "Hi"}],
            "stream": True,
        },
        params={"provider": "anthropic"},
        stream=True,
        timeout=30.0,
    )

    assert len(chunks) == 3
    assert all(isinstance(c, MessagesStreamEvent) for c in chunks)
    assert chunks[0].type == "message_start"
    assert chunks[0].message.id == "msg-1"
    assert chunks[0].message.stop_reason is None
    assert chunks[1].type == "content_block_delta"
    assert chunks[1].delta.text == "Hello"
    assert chunks[2].type == "message_stop"


@patch("requests.Session.request")
def test_create_image(mock_request, client):
    """Test the Images API (POST /images/generations)."""
    mock_request.return_value = _response_mock(
        {
            "created": 1677652288,
            "data": [{"url": "https://example.com/image.png"}],
            "usage": {"total_tokens": 100, "input_tokens": 10, "output_tokens": 90},
        }
    )

    response = client.create_image(
        prompt="A cat riding a bicycle",
        model="dall-e-3",
        provider="openai",
        n=1,
        size="1024x1024",
        quality="hd",
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/images/generations",
        params={"provider": "openai"},
        json={
            "prompt": "A cat riding a bicycle",
            "model": "dall-e-3",
            "n": 1,
            "size": "1024x1024",
            "quality": "hd",
        },
        timeout=30.0,
    )
    assert isinstance(response, ImagesResponse)
    assert response.data[0].url == "https://example.com/image.png"
    assert response.usage.total_tokens == 100


@patch("requests.Session.request")
def test_create_decision(mock_request, client):
    """Test the Decisions API (POST /decisions)."""
    mock_request.return_value = _response_mock(
        {
            "answers": [{"name": "is_spam", "type": "predicate", "value": True}],
            "usage": {"input_tokens": 12},
        }
    )

    questions = [{"type": "predicate", "name": "is_spam", "instructions": "Is this message spam?"}]
    response = client.create_decision(
        model="gpt-6-luna",
        input="Buy now!!!",
        questions=questions,
        provider="openai",
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/decisions",
        params={"provider": "openai"},
        json={"model": "gpt-6-luna", "input": "Buy now!!!", "questions": questions},
        timeout=30.0,
    )
    assert isinstance(response, Decision)
    assert response.answers[0]["value"] is True
    assert response.usage.input_tokens == 12


@patch("requests.Session.request")
def test_create_decision_not_supported(mock_request, client):
    """A provider without Decisions support yields an InferenceGatewayAPIError."""
    mock_request.return_value = _http_error_response(
        400, b'{"error": "The Decisions API is not supported by this provider yet."}'
    )

    with pytest.raises(InferenceGatewayAPIError) as exc_info:
        client.create_decision(
            model="claude-opus-4",
            input="Buy now!!!",
            questions=[{"type": "predicate", "name": "is_spam", "instructions": "Spam?"}],
            provider="anthropic",
        )

    assert exc_info.value.status_code == 400


@patch("requests.Session.request")
def test_create_image_edit(mock_request, client):
    """Test the Images Edits API (POST /images/edits)."""
    mock_request.return_value = _response_mock(
        {"created": 1677652288, "data": [{"url": "https://example.com/edited.png"}]}
    )

    image = b"fake-png-bytes"
    mask = b"fake-mask-bytes"
    response = client.create_image_edit(
        image=image,
        prompt="Add a hat",
        mask=mask,
        model="gpt-image-1",
        provider="openai",
        n=2,
        size="1024x1024",
        quality="high",
        response_format="url",
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/images/edits",
        params={"provider": "openai"},
        files={"image": image, "mask": mask},
        data={
            "prompt": "Add a hat",
            "model": "gpt-image-1",
            "n": 2,
            "size": "1024x1024",
            "quality": "high",
            "response_format": "url",
        },
        timeout=30.0,
    )
    assert isinstance(response, ImagesResponse)
    assert response.data[0].url == "https://example.com/edited.png"


@patch("requests.Session.request")
def test_create_speech(mock_request, client):
    """Test the Audio API (POST /audio/speech) returning raw audio bytes."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.content = b"\x01\x02fake-mp3-audio"
    mock_request.return_value = mock_response

    audio = client.create_speech(
        "tts-1",
        "Today is a wonderful day to build something people love!",
        "alloy",
        provider="openai",
        response_format="mp3",
        speed=1.0,
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/audio/speech",
        params={"provider": "openai"},
        json={
            "model": "tts-1",
            "input": "Today is a wonderful day to build something people love!",
            "voice": "alloy",
            "response_format": "mp3",
            "speed": 1.0,
        },
        timeout=30.0,
    )
    assert audio == b"\x01\x02fake-mp3-audio"


@patch("requests.Session.request")
def test_create_transcription(mock_request, client):
    """Test the Audio API (POST /audio/transcriptions) with a JSON response."""
    mock_response = _response_mock({"text": "Hello world"})
    mock_response.headers = {"content-type": "application/json"}
    mock_request.return_value = mock_response

    audio = b"fake-wav-bytes"
    response = client.create_transcription(
        audio,
        "local/whisper-tiny",
        language="en",
        response_format="json",
        timestamp_granularities=["word", "segment"],
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/audio/transcriptions",
        params={},
        files={"file": audio},
        data={
            "model": "local/whisper-tiny",
            "language": "en",
            "response_format": "json",
            "timestamp_granularities": ["word", "segment"],
        },
        timeout=30.0,
    )
    assert isinstance(response, CreateTranscriptionResponseJson)
    assert response.text == "Hello world"


@patch("requests.Session.request")
def test_create_transcription_text(mock_request, client):
    """Test the Audio API (POST /audio/transcriptions) with a text/plain response."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.headers = {"content-type": "text/plain; charset=utf-8"}
    mock_response.text = "Hello world\n"
    mock_request.return_value = mock_response

    response = client.create_transcription(
        b"fake-wav-bytes", "local/whisper-tiny", response_format="text"
    )

    assert response == "Hello world\n"


@patch("requests.Session.request")
def test_create_sfx(mock_request, client):
    """Test the Audio API (POST /audio/sfx) returning raw audio bytes."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.content = b"\x01\x02fake-sfx-audio"
    mock_request.return_value = mock_response

    audio = client.create_sfx(
        "elevenlabs/eleven_text_to_sound_v2",
        "distant thunder rolling over a valley",
        provider="elevenlabs",
        duration_seconds=5.0,
        prompt_influence=0.5,
        loop=False,
        response_format="mp3",
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/audio/sfx",
        params={"provider": "elevenlabs"},
        json={
            "model": "elevenlabs/eleven_text_to_sound_v2",
            "prompt": "distant thunder rolling over a valley",
            "duration_seconds": 5.0,
            "prompt_influence": 0.5,
            "loop": False,
            "response_format": "mp3",
        },
        timeout=30.0,
    )
    assert audio == b"\x01\x02fake-sfx-audio"


@patch("requests.Session.request")
def test_create_music(mock_request, client):
    """Test the Audio API (POST /audio/music) returning raw audio bytes."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.content = b"\x01\x02fake-music-audio"
    mock_request.return_value = mock_response

    audio = client.create_music(
        "elevenlabs/music_v2_5",
        "upbeat synthwave with driving bass",
        provider="elevenlabs",
        duration_seconds=30.0,
        instrumental=True,
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/audio/music",
        params={"provider": "elevenlabs"},
        json={
            "model": "elevenlabs/music_v2_5",
            "prompt": "upbeat synthwave with driving bass",
            "duration_seconds": 30.0,
            "instrumental": True,
        },
        timeout=30.0,
    )
    assert audio == b"\x01\x02fake-music-audio"


@patch("requests.Session.request")
def test_create_sfx_scores_a_video(mock_request, client):
    """Test that a video goes in the JSON body and the prompt is optional."""
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.raise_for_status.return_value = None
    mock_response.content = b"\x01\x02fake-scored-audio"
    mock_request.return_value = mock_response

    audio = client.create_sfx(
        "mirelo/sfx-2.0",
        video="https://cdn.example.com/scene.mov",
        preserve_speech=True,
        output="speech",
    )

    mock_request.assert_called_once_with(
        "POST",
        "http://test-api/v1/audio/sfx",
        params={},
        json={
            "model": "mirelo/sfx-2.0",
            "video": "https://cdn.example.com/scene.mov",
            "preserve_speech": True,
            "output": "speech",
        },
        timeout=30.0,
    )
    assert audio == b"\x01\x02fake-scored-audio"


@patch("requests.Session.request")
def test_create_sfx_validation_error(mock_request, client):
    """Test that a duration under the floor is rejected before any request."""
    with pytest.raises(InferenceGatewayValidationError):
        client.create_sfx("elevenlabs/eleven_text_to_sound_v2", "thunder", duration_seconds=0.1)

    mock_request.assert_not_called()
