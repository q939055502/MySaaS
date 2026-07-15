"""
租户 Schema 管理器
负责处理平台和租户的 schema 切换逻辑
"""

from enum import Enum
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import text

from app.core.database import set_tenant_schema


class TenantType(Enum):
    PLATFORM = "platform"
    TENANT = "tenant"


async def set_schema_by_tenant_type(session: AsyncSession, tenant_id: Optional[int], is_platform: bool = False):
    """
    根据租户类型设置相应的 schema
    
    Args:
        session: 数据库会话
        tenant_id: 租户 ID，如果为 None 则使用平台 schema
        is_platform: 是否为平台操作，如果是则使用平台 schema
    """
    if is_platform or tenant_id is None or tenant_id == 1:
        # 平台操作或未指定租户时，使用平台 schema
        await session.execute(text("SET LOCAL search_path TO platform, shared"))
    else:
        # 租户操作时，使用租户特定的 schema
        tenant_schema = f"tenant_{tenant_id}"
        await set_tenant_schema(session, tenant_schema)


def get_tenant_schema_name(tenant_id: Optional[int]) -> str:
    """
    获取租户的 schema 名称
    
    Args:
        tenant_id: 租户 ID
        
    Returns:
        schema 名称
    """
    if tenant_id is None or tenant_id == 1:
        return "platform"
    else:
        return f"tenant_{tenant_id}"