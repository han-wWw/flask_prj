"""
本文件定义了项目信息表 (project_info) 的业务逻辑层 (Service)。
"""
from datetime import datetime
from typing import List, Optional, Dict, Any, Tuple

from sqlalchemy.orm import Session
from sqlalchemy import and_

# 注意：这里改为导入 engine
from db import engine
from db.models.project_info import ProjectInfo


class ProjectInfoService:
    """
    项目信息服务类，处理所有的增删改查核心逻辑
    """

    @staticmethod
    def get_list(prj_name: Optional[str] = None, prj_status: Optional[str] = None) -> List[ProjectInfo]:
        """
        获取未删除的项目列表（支持条件过滤）
        """
        with Session(engine) as session:
            # 基础查询：排除已删除的
            query = session.query(ProjectInfo).filter(ProjectInfo.DeleteTime.is_(None))

            # 如果前端传了项目名称，进行模糊查询 (LIKE)
            if prj_name and prj_name.strip():
                query = query.filter(ProjectInfo.PrjName.like(f"%{prj_name}%"))

            # 如果前端传了状态，进行精确查询 (==)
            if prj_status and prj_status.strip():
                query = query.filter(ProjectInfo.PrjStatus == prj_status)

            # 按 ID 倒序排列，让最新添加的数据显示在最前面
            return query.order_by(ProjectInfo.Id.desc()).all()

    @staticmethod
    def get_by_id(project_id: int) -> Optional[ProjectInfo]:
        """根据 ID 获取单个未删除的项目"""
        with Session(engine) as session:
            return session.query(ProjectInfo).filter(
                ProjectInfo.Id == project_id,
                ProjectInfo.DeleteTime.is_(None)
            ).first()

    @staticmethod
    def create(data: Dict[str, Any], current_user: str = "system") -> Tuple[bool, str, Optional[ProjectInfo]]:
        """新增项目"""
        with Session(engine) as session:
            try:
                new_project = ProjectInfo(
                    **data,
                    CreateBy=current_user,
                    UpdateBy=current_user,
                    CreateTime=datetime.now(),
                    UpdateTime=datetime.now()
                )

                session.add(new_project)
                session.commit()
                session.refresh(new_project)

                return True, "添加成功", new_project

            except Exception as e:
                session.rollback()
                return False, f"添加失败: {str(e)}", None

    @staticmethod
    def update(project_id: int, data: Dict[str, Any], current_user: str = "system") -> Tuple[
        bool, str, Optional[ProjectInfo]]:
        """更新项目信息"""
        with Session(engine) as session:
            try:
                project = session.query(ProjectInfo).filter(
                    ProjectInfo.Id == project_id,
                    ProjectInfo.DeleteTime.is_(None)
                ).first()

                if not project:
                    return False, f"项目(ID={project_id})不存在或已删除", None

                # 核心亮点：直接调用基类的 update_from_dict 方法
                project.update_from_dict(data)

                # 覆盖审计字段
                project.UpdateBy = current_user
                project.UpdateTime = datetime.now()

                session.commit()
                session.refresh(project)

                return True, "更新成功", project

            except Exception as e:
                session.rollback()
                return False, f"更新失败: {str(e)}", None

    @staticmethod
    def delete(project_id: int, current_user: str = "system") -> Tuple[bool, str]:
        """软删除项目"""
        with Session(engine) as session:
            try:
                project = session.query(ProjectInfo).filter(
                    ProjectInfo.Id == project_id,
                    ProjectInfo.DeleteTime.is_(None)
                ).first()

                if not project:
                    return False, f"项目(ID={project_id})不存在或已删除"

                # 软删除：打上删除时间戳和操作人
                project.DeleteTime = datetime.now()
                project.UpdateBy = current_user

                session.commit()
                return True, "删除成功"

            except Exception as e:
                session.rollback()
                return False, f"删除失败: {str(e)}"