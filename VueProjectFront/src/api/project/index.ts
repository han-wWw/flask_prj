import request from '/@/utils/request'

export function getProjectList(params?: any) {
    return request({
			url: '/project/list', // 直接写后端的真实路由路径
			// url: '/prjproject/list', // spring专用
			method: 'get',
			params: params,
		});
}

// 获取详情
export function getProject(id: number) {
    return request({
			url: `/project/${id}`,
			// url: `/prjproject/${id}`,
			method: 'get',
		});
}

// 新增
export function addProject(data: any) {
    return request({
			url: '/project/',
			// url: '/prjproject/',
			method: 'post',
			data: data,
		});
}

// 修改
export function updateProject(id: number, data: any) {
    return request({
			url: `/project/${id}`,
			// url: `/prjproject/${id}`,
			method: 'put',
			data: data,
		});
}

// 删除
export function deleteProject(id: number) {
    return request({
			url: `/project/${id}`,
			// url: `/prjproject/${id}`,
			method: 'delete',
		});
}