"""Tests for RabbitMQ publisher modules."""

import asyncio
from unittest.mock import AsyncMock, MagicMock, patch

import aio_pika
import pytest

from kidney_io import send, worker


class _StopLoopError(Exception):
    """Sentinel exception to exit the infinite publish loop after one iteration."""


@pytest.mark.parametrize(
    ("module", "expected_exchange_type"),
    [
        (worker, aio_pika.ExchangeType.TOPIC),
        (send, aio_pika.ExchangeType.FANOUT),
    ],
)
def test_publisher_declares_exchange_and_publishes_message(
    module: object,
    expected_exchange_type: aio_pika.ExchangeType,
) -> None:
    exchange = AsyncMock()
    channel = AsyncMock()
    channel.declare_exchange.return_value = exchange

    connection = MagicMock()
    connection.__aenter__ = AsyncMock(return_value=connection)
    connection.__aexit__ = AsyncMock(return_value=None)
    connection.channel = AsyncMock(return_value=channel)

    with (
        patch.object(
            aio_pika,
            "connect_robust",
            AsyncMock(return_value=connection),
        ) as mock_connect,
        patch.object(
            asyncio,
            "sleep",
            AsyncMock(side_effect=_StopLoopError),
        ),
    ):
        with pytest.raises(_StopLoopError):
            asyncio.run(module.main())

    mock_connect.assert_awaited_once_with(module.AMQP_URL)
    channel.declare_exchange.assert_awaited_once_with(
        module.EXCHANGE_NAME,
        expected_exchange_type,
    )
    exchange.publish.assert_awaited_once()
    message, = exchange.publish.call_args.args
    assert message.body.startswith(b"cur time ")
    assert exchange.publish.call_args.kwargs == {"routing_key": module.ROUTING_KEY}
