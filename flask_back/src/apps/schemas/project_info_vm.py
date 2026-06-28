"""
此文件定义了 项目信息 相关的数据模型。
"""
from apps.schemas.common import *


class ProjectInfoReq(BaseModel):
    """
    项目信息请求模型 (主要用于列表查询的过滤条件，或者新增/修改的入参)
    """
    PrjName: Optional[str] = Field(default=None, description="项目名称")
    PrjCode: Optional[str] = Field(default=None, description="项目编号")
    PrjStatus: Optional[str] = Field(default=None, description="项目状态")
    Manager: Optional[str] = Field(default=None, description="项目经理")
    # ... 如果需要更严格的入参校验，可以在这里加更多字段


class ProjectInfoResp(BaseResponse):
    """
    项目信息响应模型 (用于格式化返回给前端的数据)
    """
    Id: Optional[int] = Field(default=None, alias='Id', description="主键ID")
    PrjName: Optional[str] = Field(default=None, alias='PrjName', description="项目名称")
    PrjCode: Optional[str] = Field(default=None, alias='PrjCode', description="项目编号")
    PrjType: Optional[int] = Field(default=None, alias='PrjType', description="项目类型")
    PrjStatus: Optional[str] = Field(default=None, alias='PrjStatus', description="项目状态")
    PrjDesc: Optional[str] = Field(default=None, alias='PrjDesc', description="项目描述")
    StartDate: Optional[datetime] = Field(default=None, alias='StartDate', description="开始日期")
    EndDate: Optional[datetime] = Field(default=None, alias='EndDate', description="结束日期")
    Manager: Optional[str] = Field(default=None, alias='Manager', description="项目经理")
    Money: Optional[float] = Field(default=None, alias='Money', description="项目金额")
    Remark: Optional[str] = Field(default=None, alias='Remark', description="备注")

    # 审计与追踪字段
    CreateBy: Optional[str] = Field(default=None, alias='CreateBy', description="创建人")
    UpdateBy: Optional[str] = Field(default=None, alias='UpdateBy', description="更新人")
    CreateTime: Optional[datetime] = Field(default=None, alias='CreateTime', description="创建时间")
    UpdateTime: Optional[datetime] = Field(default=None, alias='UpdateTime', description="更新时间")
    DeleteTime: Optional[datetime] = Field(default=None, alias='DeleteTime', description="删除时间")

    # 必须要有：允许使用字段名填充，否则返回的很多字段为null
    model_config = {
        "populate_by_name": True
    }