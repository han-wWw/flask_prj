<template>
	<div class="app-container">
		<el-form :model="queryParams" ref="queryRef" :inline="true" v-show="showSearch" class="search-form">
			<el-form-item label="项目名称" prop="PrjName">
				<el-input v-model="queryParams.PrjName" placeholder="请输入项目名称" clearable @keyup.enter="handleQuery" />
			</el-form-item>
			<el-form-item label="项目状态" prop="PrjStatus">
				<el-select v-model="queryParams.PrjStatus" placeholder="请选择状态" clearable style="width: 200px">
					<el-option label="正常" value="正常" />
					<el-option label="已完成" value="已完成" />
					<el-option label="停用" value="停用" />
				</el-select>
			</el-form-item>
			<el-form-item>
				<el-button type="primary" icon="Search" @click="handleQuery">搜索</el-button>
				<el-button icon="Refresh" @click="resetQuery">重置</el-button>
			</el-form-item>
		</el-form>

		<el-row :gutter="10" class="mb8">
			<el-col :span="1.5">
				<el-button type="primary" plain icon="Plus" @click="handleAdd">新增</el-button>
			</el-col>
			<div class="right-toolbar">
				<el-tooltip content="刷新" placement="top">
					<el-button circle icon="Refresh" @click="getList" />
				</el-tooltip>
			</div>
		</el-row>

		<el-table v-loading="loading" :data="tableData" border style="width: 100%; margin-top: 15px">
			<el-table-column label="ID" align="center" prop="Id" width="80" />
			<el-table-column label="项目名称" align="center" prop="PrjName" min-width="150" show-overflow-tooltip />
			<el-table-column label="项目编号" align="center" prop="PrjCode" width="120" />
			<el-table-column label="项目经理" align="center" prop="Manager" width="100" />
			<el-table-column label="项目金额(元)" align="center" prop="Money" width="120">
				<template #default="scope">
					<span v-if="scope.row.Money !== null">¥ {{ scope.row.Money }}</span>
					<span v-else>-</span>
				</template>
			</el-table-column>
			<el-table-column label="状态" align="center" prop="PrjStatus" width="100">
				<template #default="scope">
					<el-tag :type="scope.row.PrjStatus === '正常' ? 'success' : 'info'">
						{{ scope.row.PrjStatus || '未知' }}
					</el-tag>
				</template>
			</el-table-column>
			<el-table-column label="创建时间" align="center" prop="CreateTime" width="160" />
			<el-table-column label="操作" align="center" width="180" class-name="small-padding fixed-width" fixed="right">
				<template #default="scope">
					<el-button link type="primary" icon="Edit" @click="handleEdit(scope.row)">修改</el-button>
					<el-button link type="danger" icon="Delete" @click="handleDelete(scope.row)">删除</el-button>
				</template>
			</el-table-column>
		</el-table>
		<el-pagination
			v-model:current-page="queryParams.pageNum"
			v-model:page-size="queryParams.pageSize"
			:total="total"
			:page-sizes="[10, 20, 30, 40]"
			layout="total, sizes, prev, pager, next, jumper"
			@size-change="getList"
			@current-change="getList"
			style="margin-top: 15px; text-align: right"
		/>

		<el-dialog :title="dialog.title" v-model="dialog.visible" width="600px" append-to-body>
			<el-form ref="projectFormRef" :model="form" :rules="rules" label-width="100px">
				<el-row>
					<el-col :span="12">
						<el-form-item label="项目名称" prop="PrjName">
							<el-input v-model="form.PrjName" placeholder="请输入项目名称" />
						</el-form-item>
					</el-col>
					<el-col :span="12">
						<el-form-item label="项目编号" prop="PrjCode">
							<el-input v-model="form.PrjCode" placeholder="请输入项目编号" />
						</el-form-item>
					</el-col>
				</el-row>

				<el-row>
					<el-col :span="12">
						<el-form-item label="项目经理" prop="Manager">
							<el-input v-model="form.Manager" placeholder="请输入经理姓名" />
						</el-form-item>
					</el-col>
					<el-col :span="12">
						<el-form-item label="项目金额" prop="Money">
							<el-input-number v-model="form.Money" :precision="2" :step="1000" :min="0" placeholder="请输入金额" style="width: 100%" />
						</el-form-item>
					</el-col>
				</el-row>

				<el-row>
					<el-col :span="12">
						<el-form-item label="项目状态" prop="PrjStatus">
							<el-select v-model="form.PrjStatus" placeholder="请选择状态" style="width: 100%">
								<el-option label="正常" value="正常" />
								<el-option label="已完成" value="已完成" />
								<el-option label="停用" value="停用" />
							</el-select>
						</el-form-item>
					</el-col>
					<el-col :span="12">
						<el-form-item label="项目类型" prop="PrjType">
							<el-input-number v-model="form.PrjType" :min="1" placeholder="类型字典值" style="width: 100%" />
						</el-form-item>
					</el-col>
				</el-row>

				<el-form-item label="项目描述" prop="PrjDesc">
					<el-input v-model="form.PrjDesc" type="textarea" placeholder="请输入描述内容" />
				</el-form-item>

				<el-form-item label="备注" prop="Remark">
					<el-input v-model="form.Remark" type="textarea" placeholder="请输入备注" />
				</el-form-item>
			</el-form>

			<template #footer>
				<div class="dialog-footer">
					<el-button type="primary" @click="submitForm">确 定</el-button>
					<el-button @click="cancel">取 消</el-button>
				</div>
			</template>
		</el-dialog>
	</div>
</template>

<script setup lang="ts">
import { ref, reactive, onMounted } from 'vue';
import { ElMessage, ElMessageBox, FormInstance, FormRules } from 'element-plus';

// 引入我们刚才封装好的 API 接口
import { getProjectList, getProject, addProject, updateProject, deleteProject } from '/@/api/project';

// TS 接口定义
interface ProjectForm {
	Id?: number;
	PrjName: string;
	PrjCode: string;
	PrjType?: number | null;
	PrjStatus: string;
	PrjDesc?: string;
	Manager?: string;
	Money?: number | null;
	Remark?: string;
}

// ================= 状态定义 =================
const showSearch = ref(true);
const loading = ref(false);
const tableData = ref<ProjectForm[]>([]);
const total = ref(0);

const queryRef = ref<FormInstance>();
const queryParams = reactive({
	pageNum: 1,
	pageSize: 10,
	PrjName: '',
	PrjStatus: '',
});

const dialog = reactive({
	visible: false,
	title: '',
});

const projectFormRef = ref<FormInstance>();
const form = ref<ProjectForm>({
	Id: undefined,
	PrjName: '',
	PrjCode: '',
	PrjType: null,
	PrjStatus: '正常',
	PrjDesc: '',
	Manager: '',
	Money: null,
	Remark: '',
});

// 表单校验规则
const rules = reactive<FormRules>({
	PrjName: [{ required: true, message: '项目名称不能为空', trigger: 'blur' }],
	PrjCode: [{ required: true, message: '项目编号不能为空', trigger: 'blur' }],
});

// ================= 方法定义 =================

/** 查询项目列表 */
const getList = async () => {
	loading.value = true;
	try {
		// 因为你的 request.ts 已经 return response.data 了，所以这里拿到的 res 直接就是后端的 JSON 对象
		const res: any = await getProjectList(queryParams);
		tableData.value = res.data || [];
		total.value = res.total || tableData.value.length;
	} catch (error) {
		// 错误在 request.ts 里统一拦截了，这里可以不处理
		console.error(error);
	} finally {
		loading.value = false;
	}
};

/** 搜索按钮操作 */
const handleQuery = () => {
	queryParams.pageNum = 1;
	getList();
};

/** 重置按钮操作 */
const resetQuery = () => {
	if (queryRef.value) {
		queryRef.value.resetFields();
	}
	handleQuery();
};

/** 取消按钮 */
const cancel = () => {
	dialog.visible = false;
	resetForm();
};

/** 表单重置 */
const resetForm = () => {
	form.value = {
		Id: undefined,
		PrjName: '',
		PrjCode: '',
		PrjType: null,
		PrjStatus: '正常',
		PrjDesc: '',
		Manager: '',
		Money: null,
		Remark: '',
	};
	if (projectFormRef.value) {
		projectFormRef.value.resetFields();
	}
};

/** 新增按钮操作 */
const handleAdd = () => {
	resetForm();
	dialog.title = '添加项目信息';
	dialog.visible = true;
};

/** 修改按钮操作 */
const handleEdit = async (row: any) => {
	resetForm();
	const id = row.Id || row.id;
	try {
		const res: any = await getProject(id);
		form.value = { ...res.data };
		dialog.title = '修改项目信息';
		dialog.visible = true;
	} catch (error) {
		console.error(error);
	}
};

/** 提交按钮 */
const submitForm = async () => {
	if (!projectFormRef.value) return;
	await projectFormRef.value.validate(async (valid) => {
		if (valid) {
			try {
				if (form.value.Id) {
					await updateProject(form.value.Id, form.value);
					ElMessage.success('修改成功');
				} else {
					await addProject(form.value);
					ElMessage.success('新增成功');
				}
				dialog.visible = false;
				getList();
			} catch (error: any) {
				console.error(error);
			}
		}
	});
};

/** 删除按钮操作 */
const handleDelete = (row: any) => {
	const id = row.Id || row.id;
	ElMessageBox.confirm(`是否确认删除项目名称为"${row.PrjName}"的数据项？`, '系统提示', {
		confirmButtonText: '确定',
		cancelButtonText: '取消',
		type: 'warning',
	})
		.then(async () => {
			await deleteProject(id);
			ElMessage.success('删除成功');
			getList();
		})
		.catch(() => {
			// 取消
		});
};

// ================= 生命周期 =================
onMounted(() => {
	getList();
});
</script>

<style scoped>
.app-container {
	padding: 20px;
	background-color: #fff;
	border-radius: 4px;
}
.search-form {
	margin-bottom: 20px;
}
.right-toolbar {
	float: right;
	margin-right: 10px;
}
.mb8 {
	margin-bottom: 8px;
}
</style>