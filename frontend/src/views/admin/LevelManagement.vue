<template>
  <div class="level-management-container">
    <h1 class="page-title">Level Management</h1>
    
    <div class="top-actions">
      <el-button type="primary" @click="openForm()" icon="Plus">Create Level</el-button>
      <el-input 
        v-model="searchQuery" 
        placeholder="Search levels..." 
        class="search-input" 
        clearable 
        prefix-icon="Search"
      />
    </div>

    <el-card class="level-table-card">
      <template #header>
        <div class="card-header">
          <h3>Level List</h3>
          <el-tag type="info">Total: {{ levels.length }} levels</el-tag>
        </div>
      </template>
      
      <el-table 
        :data="filteredLevels" 
        v-loading="loading" 
        style="width: 100%"
        border
        stripe
        highlight-current-row
        empty-text="No levels available, please add some"
      >
        <el-table-column prop="order" label="Order" width="80" sortable align="center"></el-table-column>
        <el-table-column prop="name" label="Level Name" min-width="150" show-overflow-tooltip></el-table-column>
        <el-table-column prop="description" label="Description" min-width="250" show-overflow-tooltip></el-table-column>
        <el-table-column label="Actions" width="250" align="center">
          <template #default="scope">
            <el-button-group>
              <el-button size="small" type="primary" @click="openForm(scope.row)" icon="Edit">
                Edit
              </el-button>
              <el-button size="small" type="success" @click="manageEmails(scope.row.id)" icon="Message">
                Manage Emails
              </el-button>
              <el-button size="small" type="danger" @click="handleDelete(scope.row.id)" icon="Delete">
                Delete
              </el-button>
            </el-button-group>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- Create/Edit Level Dialog -->
    <el-dialog 
      v-model="formVisible" 
      :title="formTitle" 
      width="60%"
      destroy-on-close
      top="5vh"
    >
      <el-form 
        :model="currentLevel" 
        :rules="rules" 
        ref="levelForm" 
        label-width="120px"
        label-position="top"
      >
        <el-row :gutter="20">
          <el-col :span="16">
            <el-form-item label="Level Name" prop="name">
              <el-input v-model="currentLevel.name" placeholder="Please enter level name"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="Level Order" prop="order">
              <el-input-number v-model="currentLevel.order" :min="1" style="width: 100%"></el-input-number>
            </el-form-item>
          </el-col>
        </el-row>
        
        <el-form-item label="Level Description" prop="description">
          <el-input 
            type="textarea" 
            v-model="currentLevel.description" 
            :rows="3"
            placeholder="Please enter level description, this will be shown to players"
          ></el-input>
        </el-form-item>
        
        <el-form-item label="Level Summary" prop="trick_summary">
          <el-input 
            type="textarea" 
            v-model="currentLevel.trick_summary" 
            :rows="5" 
            placeholder="Provide a comprehensive summary of all phishing techniques in this level, this will be shown to players after completing the level"
          ></el-input>
        </el-form-item>
      </el-form>
      <template #footer>
        <div class="dialog-footer">
          <el-button @click="formVisible = false">Cancel</el-button>
          <el-button type="primary" @click="handleSubmit" :loading="submitting">
            {{ isEdit ? 'Save Changes' : 'Create Level' }}
          </el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import { useAdminStore } from '@/stores/admin';
import { ElMessage, ElMessageBox } from 'element-plus';
import { useRouter } from 'vue-router';

const adminStore = useAdminStore();
const router = useRouter();
const levels = computed(() => adminStore.levels);
const loading = computed(() => adminStore.loading);
const searchQuery = ref('');
const submitting = ref(false);

const formVisible = ref(false);
const isEdit = ref(false);
const currentLevel = ref({});
const levelForm = ref(null);

const formTitle = computed(() => (isEdit.value ? 'Edit Level' : 'Create Level'));

// Filtered level list
const filteredLevels = computed(() => {
  if (!searchQuery.value) return levels.value;
  
  const query = searchQuery.value.toLowerCase();
  return levels.value.filter(level => 
    level.name.toLowerCase().includes(query) || 
    level.description.toLowerCase().includes(query)
  );
});

const rules = {
  name: [{ required: true, message: 'Please enter level name', trigger: 'blur' }],
  order: [{ required: true, message: 'Please enter level order', trigger: 'blur' }],
  description: [{ required: true, message: 'Please enter level description', trigger: 'blur' }],
  trick_summary: [{ required: true, message: 'Please enter level summary', trigger: 'blur' }],
};

const fetchLevels = async () => {
  const { success, message } = await adminStore.fetchLevels();
  if (!success) {
    ElMessage.error(message);
  }
};

onMounted(fetchLevels);

const openForm = (level = null) => {
  if (level) {
    isEdit.value = true;
    currentLevel.value = { ...level };
  } else {
    isEdit.value = false;
    currentLevel.value = { name: '', description: '', order: 1, trick_summary: '' };
  }
  formVisible.value = true;
};

const handleSubmit = async () => {
  if (!levelForm.value) return;
  
  try {
    await levelForm.value.validate();
    submitting.value = true;
    
    const action = isEdit.value ? adminStore.updateLevel : adminStore.createLevel;
    const { success, message, data } = await action(currentLevel.value);
    
    if (success) {
      ElMessage.success(isEdit.value ? 'Level updated successfully' : 'Level created successfully');
      formVisible.value = false;
      await fetchLevels();
      
      // If creating a new level, redirect to email management page
      if (!isEdit.value && data && data.id) {
        ElMessageBox.confirm(
          'Level created successfully, would you like to add emails now?',
          'Confirm',
          {
            confirmButtonText: 'Add Emails',
            cancelButtonText: 'Later',
            type: 'success'
          }
        ).then(() => {
          manageEmails(data.id);
        }).catch(() => {
          // User chose later, do nothing
        });
      }
    } else {
      ElMessage.error(message);
    }
  } catch (error) {
    console.error('Submission failed:', error);
    ElMessage.error('Submission failed: ' + (error.message || 'Unknown error'));
  } finally {
    submitting.value = false;
  }
};

// Manage level emails
const manageEmails = (levelId) => {
  router.push({ name: 'AdminEmails', params: { levelId } });
};

const handleDelete = (id) => {
  ElMessageBox.confirm('Are you sure you want to delete this level? All emails under it will also be deleted.', 'Warning', {
    confirmButtonText: 'Confirm Delete',
    cancelButtonText: 'Cancel',
    type: 'warning',
    confirmButtonClass: 'el-button--danger'
  }).then(async () => {
    loading.value = true;
    try {
      const { success, message } = await adminStore.deleteLevel(id);
      if (success) {
        ElMessage.success('Deleted successfully');
        fetchLevels();
      } else {
        ElMessage.error(message);
      }
    } catch (error) {
      ElMessage.error('Deletion failed: ' + (error.message || 'Unknown error'));
    } finally {
      loading.value = false;
    }
  }).catch(() => {
    // User cancelled deletion, do nothing
  });
};
</script>

<style scoped>
.level-management-container {
  padding: 24px;
}

.page-title {
  font-size: 24px;
  font-weight: bold;
  margin-bottom: 20px;
  color: #303133;
}

.top-actions {
  display: flex;
  justify-content: space-between;
  margin-bottom: 20px;
}

.search-input {
  width: 300px;
}

.level-table-card {
  margin-bottom: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.card-header h3 {
  margin: 0;
  font-size: 18px;
}

.dialog-footer {
  display: flex;
  justify-content: flex-end;
}
</style>