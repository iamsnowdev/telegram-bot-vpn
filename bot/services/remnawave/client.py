# Remnawave Panel v3.4.11
import aiohttp

from typing import Literal, Any

from bot.config import config

from bot.schemas.remnawave import (
    UserResponseDto,
    ResolveUserResponseDto
)


status_literal = Literal[
    "ACTIVE",
    "DISABLED",
    "LIMITED",
    "EXPIRED"
]
traffic_limit_strategy_literal = Literal[
    "NO_RESET",
    "DAY",
    "WEEK",
    "MONTH",
    "MONTH_ROLLING"
]


class RemnawaveClient:
    def __init__(
        self,
        domain: str,
        token: str
    ):
        self.api_url = f"{domain.rstrip('/')}/api"
        self.token = token

    def headers(self) -> dict[str, str]:
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.token}"
        }


    # Users Controller | https://docs.rw/api/#tag/users-controller

    # Create a new user | https://docs.rw/api/#tag/users-controller/POST/api/users
    async def create_user(
        self,
        username: str,
        expire_at: str,
        status: status_literal | None = "ACTIVE",
        short_uuid: str | None = None,
        trojan_password: str | None = None,
        vless_uuid: str | None = None,
        ss_password: str | None = None,
        traffic_limit_bytes: int | None = 0,
        traffic_limit_strategy: traffic_limit_strategy_literal | None = "MONTH_ROLLING",
        created_at: str | None = None,
        last_traffic_reset_at: str | None = None,
        description: str | None = None,
        tag: str | None = None,
        telegram_id: int | None = None,
        email: str | None = None,
        hwid_device_limit: int | None = 0,
        active_internal_squads: list[str] | None = None,
        external_squad_uuid: str | None = None
    ) -> UserResponseDto:
        payload: dict[str, Any] = {
            "username": username,
            "expireAt": expire_at,
            "status": status,
            "trafficLimitBytes": traffic_limit_bytes,
            "trafficLimitStrategy": traffic_limit_strategy,
            "hwidDeviceLimit": hwid_device_limit
        }
        optional_fields: dict[str, Any] = {
            "shortUuid": short_uuid,
            "trojanPassword": trojan_password,
            "vlessUuid": vless_uuid,
            "ssPassword": ss_password,
            "createdAt": created_at,
            "lastTrafficResetAt": last_traffic_reset_at,
            "description": description,
            "tag": tag,
            "telegramId": telegram_id,
            "email": email,
            "activeInternalSquads": active_internal_squads,
            "externalSquadUuid": external_squad_uuid
        }

        for api_key, value in optional_fields.items():
            if value is not None:
                payload[api_key] = value

        async with aiohttp.ClientSession() as session:
            async with session.post(
                url=f"{self.api_url}/users",
                headers=self.headers(),
                json=payload
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Update a user | https://docs.rw/api/#tag/users-controller/PATCH/api/users
    async def update_user(
        self,
        username: str | None,
        id: int | None,
        status: status_literal | None = None,
        traffic_limit_bytes: int | None = None,
        traffic_limit_strategy: traffic_limit_strategy_literal | None = None,
        expire_at: str | None = None,
        description: str | None = None,
        tag: str | None = None,
        telegram_id: int | None = None,
        email: str | None = None,
        hwid_device_limit: int | None = None,
        active_internal_squads: list[str] | None = None,
        external_squad_uuid: str | None = None
    ) -> UserResponseDto:
        payload: dict[str, Any] = {}

        if username is not None and id is None:
            payload["username"] = username
        elif username is None and id is not None:
            payload["id"] = id
        else:
            ValueError("To update a user, you need to specify a uuid or username")

        optional_fields: dict[str, Any] = {
            "status": status,
            "trafficLimitBytes": traffic_limit_bytes,
            "trafficLimitStrategy": traffic_limit_strategy,
            "expireAt": expire_at,
            "description": description,
            "tag": tag,
            "telegramId": telegram_id,
            "email": email,
            "hwidDeviceLimit": hwid_device_limit,
            "activeInternalSquads": active_internal_squads,
            "externalSquadUuid": external_squad_uuid
        }

        for api_key, value in optional_fields.items():
            if value is not None:
                payload[api_key] = value

        if len(payload) == 1:
            return ValueError("Payload must have minimum 2 values")

        async with aiohttp.ClientSession() as session:
            async with session.patch(
                url=f"{self.api_url}/users",
                headers=self.headers(),
                json=payload
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Delete user | https://docs.rw/api/#tag/users-controller/DELETE/api/users/{userId}
    async def delete_user(
        self,
        user_id: int
    ) -> None:
        async with aiohttp.ClientSession() as session:
            async with session.delete(
                url=f"{self.api_url}/users/{user_id}",
                headers=self.headers()
            ) as response:
                response.raise_for_status()
                return


    # Get user by ID | https://docs.rw/api/#tag/users-controller/GET/api/users/{userId}
    async def get_user_by_id(
        self,
        user_id: int
    ) -> UserResponseDto:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                url=f"{self.api_url}/users/{user_id}",
                headers=self.headers()
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Get user by Short UUID | https://docs.rw/api/#tag/users-controller/GET/api/users/by-short-uuid/{shortUuid}
    async def get_user_by_short_uuid(
        self,
        short_uuid: str
    ) -> UserResponseDto:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                url=f"{self.api_url}/users/by-short-uuid/{short_uuid}",
                headers=self.headers()
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Get user by username | https://docs.rw/api/#tag/users-controller/GET/api/users/by-username/{username}
    async def get_user_by_username(
        self,
        username: str
    ) -> UserResponseDto:
        async with aiohttp.ClientSession() as session:
            async with session.get(
                url=f"{self.api_url}/users/by-username/{username}",
                headers=self.headers()
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Revoke user subscription | https://docs.rw/api/#tag/users-controller/POST/api/users/{userId}/actions/revoke
    async def revoke_user_subscription(
        self,
        user_id: int,
        revoke_only_passwords: bool | None = None,
        short_uuid: str | None = None
    ) -> UserResponseDto:
        payload: dict[str, Any] = {}
        optional_fields: dict[str, Any] = {
            "revokeOnlyPasswords": revoke_only_passwords,
            "shortUuid": short_uuid
        }

        for api_key, value in optional_fields.items():
            if value is not None:
                payload[api_key] = value

        async with aiohttp.ClientSession() as session:
            async with session.post(
                url=f"{self.api_url}/users/{user_id}/actions/revoke",
                headers=self.headers(),
                json=payload
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Disable user | https://docs.rw/api/#tag/users-controller/POST/api/users/{userId}/actions/disable
    async def disable_user(
        self,
        user_id: int
    ) -> UserResponseDto:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url=f"{self.api_url}/users/{user_id}/actions/disable",
                headers=self.headers()
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Enable user | https://docs.rw/api/#tag/users-controller/POST/api/users/{userId}/actions/enable
    async def enable_user(
        self,
        user_id: int
    ) -> UserResponseDto:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url=f"{self.api_url}/users/{user_id}/actions/enable",
                headers=self.headers()
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Reset user traffic | https://docs.rw/api/#tag/users-controller/POST/api/users/{userId}/actions/reset-traffic
    async def reset_user_traffic(
        self,
        user_id: int
    ) -> UserResponseDto:
        async with aiohttp.ClientSession() as session:
            async with session.post(
                url=f"{self.api_url}/users/{user_id}/actions/reset-traffic",
                headers=self.headers()
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Extend user expiration date | https://docs.rw/api/#tag/users-controller/POST/api/users/{userId}/actions/extend
    async def extend_user_expiration_date(
        self,
        user_id: int,
        days: int
    ) -> UserResponseDto:
        payload: dict[str, int] = {
            "days": days
        }

        async with aiohttp.ClientSession() as session:
            async with session.post(
                url=f"{self.api_url}/users/{user_id}/actions/extend",
                headers=self.headers(),
                json=payload
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return UserResponseDto.model_validate(data)


    # Resolve a user | https://docs.rw/api/#tag/users-controller/POST/api/users/resolve
    async def resolve_user(
        self,
        id: int | None = None,
        short_uuid: str | None = None,
        username : str | None = None
    ) -> ResolveUserResponseDto:
        payload: dict[str, Any] = {}

        for api_key, value in {
            "id": id,
            "shortUuid": short_uuid,
            "username": username
        }.items():
            if value is not None:
                payload[api_key] = value

        if len(payload) != 1:
            return ValueError("Only 1 parameter needs to be passed: id, short_uuid, username")

        async with aiohttp.ClientSession() as session:
            async with session.post(
                url=f"{self.api_url}/users/resolve",
                headers=self.headers(),
                json=payload
            ) as response:
                response.raise_for_status()
                data = await response.json()

                return ResolveUserResponseDto.model_validate(data)


remnawave_client = RemnawaveClient(
    domain=config.remna_domain,
    token=config.remna_token
)