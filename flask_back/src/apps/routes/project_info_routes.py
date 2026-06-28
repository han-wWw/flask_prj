"""
项目信息 API 路由
"""
from flask import request, jsonify
from db.services.project_info_service import ProjectInfoService
from apps.schemas.project_info_vm import ProjectInfoReq, ProjectInfoResp
from apps import DDetBlueprint

# 使用 DDetBlueprint 创建蓝图，它会自动将自己注册到 _blueprints 列表中
project_bp = DDetBlueprint('project_info', __name__, url_prefix='/project')


@project_bp.route('/list', methods=['GET'])
def get_project_list():
    """获取所有未删除的项目列表（带搜索）"""
    # 1. 接收前端传过来的 GET 请求查询参数
    prj_name = request.args.get('PrjName')
    prj_status = request.args.get('PrjStatus')

    # 2. 将参数传给 Service 层进行过滤
    projects = ProjectInfoService.get_list(prj_name=prj_name, prj_status=prj_status)

    # 3. 序列化数据
    data = [ProjectInfoResp.model_validate(p).model_dump(by_alias=True) for p in projects]

    # 4. 返回前端 (顺便把查询到的总条数 total 也返回去，方便前端分页条显示)
    return jsonify({
        "code": 200,
        "msg": "success",
        "data": data,
        "total": len(data)
    })


@project_bp.route('/<int:project_id>', methods=['GET'])
def get_project(project_id):
    """根据 ID 获取单个项目"""
    project = ProjectInfoService.get_by_id(project_id)
    if not project:
        return jsonify({"code": 404, "msg": "项目不存在或已删除", "data": None})

    data = ProjectInfoResp.model_validate(project).model_dump(by_alias=True)
    return jsonify({"code": 200, "msg": "success", "data": data})


@project_bp.route('/', methods=['POST'])
def add_project():
    """新增项目"""
    try:
        # 使用 ProjectInfoReq 校验前端传来的 JSON
        req_data = request.get_json()
        validated_data = ProjectInfoReq(**req_data).model_dump(exclude_none=True)
    except Exception as e:
        return jsonify({"code": 400, "msg": f"参数校验失败: {str(e)}", "data": None})

    # TODO: 实际项目中这里从 token 或全局对象获取当前用户
    current_user = "admin"

    success, msg, new_project = ProjectInfoService.create(validated_data, current_user)
    if success:
        data = ProjectInfoResp.model_validate(new_project).model_dump(by_alias=True)
        return jsonify({"code": 200, "msg": msg, "data": data})

    return jsonify({"code": 500, "msg": msg, "data": None})


@project_bp.route('/<int:project_id>', methods=['PUT'])
def update_project(project_id):
    """更新项目"""
    try:
        req_data = request.get_json()
        validated_data = ProjectInfoReq(**req_data).model_dump(exclude_none=True)
    except Exception as e:
        return jsonify({"code": 400, "msg": f"参数校验失败: {str(e)}", "data": None})

    current_user = "admin"

    success, msg, updated_project = ProjectInfoService.update(project_id, validated_data, current_user)
    if success:
        data = ProjectInfoResp.model_validate(updated_project).model_dump(by_alias=True)
        return jsonify({"code": 200, "msg": msg, "data": data})

    return jsonify({"code": 500, "msg": msg, "data": None})


@project_bp.route('/<int:project_id>', methods=['DELETE'])
def delete_project(project_id):
    """软删除项目"""
    current_user = "admin"
    success, msg = ProjectInfoService.delete(project_id, current_user)
    if success:
        return jsonify({"code": 200, "msg": msg, "data": None})
    return jsonify({"code": 500, "msg": msg, "data": None})