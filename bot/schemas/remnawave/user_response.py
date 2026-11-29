from pydantic import BaseModel

from bot.schemas.pydantic.camel_model import CamelModel


class ActiveInternalSquads(BaseModel):
    uuid: str
    name: str


class UserTraffic(CamelModel):
    used_traffic_bytes: int
    lifetime_used_traffic_bytes: int
    online_at: str | None
    first_connected_at: str | None
    last_connected_node_uuid: str | None


class RemnawaveUser(CamelModel):
    id: int
    short_uuid: str
    username: str
    status: str
    traffic_limit_bytes: int
    traffic_limit_strategy: str
    expire_at: str
    telegram_id: int | None
    email: str | None
    description: str | None
    tag: str | None
    hwid_device_limit: int | None
    external_squad_uuid: str | None
    trojan_password: str
    vless_uuid: str
    ss_password: str
    last_triggered_threshold: int
    sub_revoked_at: str | None
    last_traffic_reset_at: str | None
    created_at: str
    updated_at: str
    subscription_url: str
    active_internal_squads: list[ActiveInternalSquads]
    user_traffic: UserTraffic


class UserResponseDto(BaseModel):
    response: RemnawaveUser