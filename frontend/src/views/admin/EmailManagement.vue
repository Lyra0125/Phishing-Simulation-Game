<template>
  <div class="email-management">
    <el-page-header @back="goBack" :title="`Back to Level Management`" :content="`Email Management - ${levelName}`" />
    
    <div class="email-management-content">
      <div class="top-actions">
        <el-button type="primary" @click="openEmailDialog()" icon="Plus">Create Email</el-button>
        <el-input 
          v-model="searchQuery" 
          placeholder="Search emails..." 
          class="search-input" 
          clearable 
          prefix-icon="Search"
        />
      </div>
      
      <el-card class="email-table-card">
        <template #header>
          <div class="card-header">
            <h3>Email List</h3>
            <div class="email-stats">
              <el-tag type="info">Total: {{ emails.length }}</el-tag>
              <el-tag type="danger">Phishing: {{ phishingCount }}</el-tag>
              <el-tag type="success">Normal: {{ normalCount }}</el-tag>
            </div>
          </div>
        </template>
        
        <el-table 
          :data="filteredEmails" 
          v-loading="loading" 
          style="width: 100%"
          border
          stripe
          highlight-current-row
          empty-text="No emails available, please add some"
        >
          <el-table-column prop="subject" label="Email Subject" min-width="250" show-overflow-tooltip>
            <template #default="scope">
              <div class="email-subject">
                <el-icon v-if="scope.row.is_phishing" class="warning-icon" color="#F56C6C"><WarningFilled /></el-icon>
                <span>{{ scope.row.subject }}</span>
              </div>
            </template>
          </el-table-column>
          <el-table-column prop="sender" label="Sender" min-width="200" show-overflow-tooltip></el-table-column>
          <el-table-column prop="is_phishing" label="Type" width="120" align="center">
            <template #default="scope">
              <el-tag :type="scope.row.is_phishing ? 'danger' : 'success'">
                {{ scope.row.is_phishing ? 'Phishing' : 'Normal' }}
              </el-tag>
            </template>
          </el-table-column>
          <el-table-column label="Actions" width="200" align="center">
            <template #default="scope">
              <el-button-group>
                <el-button size="small" type="primary" @click="openEmailDialog(scope.row)" icon="Edit">
                  Edit
                </el-button>
                <el-button size="small" type="danger" @click="handleDelete(scope.row.id)" icon="Delete">
                  Delete
                </el-button>
              </el-button-group>
            </template>
          </el-table-column>
        </el-table>
      </el-card>
    </div>

    <!-- Create/Edit Email Dialog -->
    <el-dialog 
      v-model="dialogVisible"
      :title="isEdit ? 'Edit Email' : 'Create Email'"
      width="60%"
      @close="onDialogClose"
      destroy-on-close
      top="5vh"
    >
      <el-form 
        :model="currentEmail" 
        :rules="formRules" 
        ref="emailForm" 
        label-width="120px"
        label-position="top"
      >
        <el-row :gutter="20">
          <el-col :span="12">
            <el-form-item label="Sender" prop="sender">
              <el-input v-model="currentEmail.sender" placeholder="Please enter sender email address"></el-input>
            </el-form-item>
          </el-col>
          <el-col :span="12">
            <el-form-item label="Email Subject" prop="subject">
              <el-input v-model="currentEmail.subject" placeholder="Please enter email subject"></el-input>
            </el-form-item>
          </el-col>
        </el-row>
        
        <el-form-item label="Email Content" prop="content">
          <div class="editor-container" v-if="editorVisible">
            <Ckeditor
              :editor="editor"
              v-model="currentEmail.content"
              :config="editorConfig"
              @ready="onEditorReady"
            ></Ckeditor>
          </div>
        </el-form-item>
        
        <el-form-item label="Email Type">
          <el-radio-group v-model="currentEmail.is_phishing">
            <el-radio :label="false">Normal Email</el-radio>
            <el-radio :label="true">Phishing Email</el-radio>
          </el-radio-group>
        </el-form-item>
        
        <el-form-item v-if="currentEmail.is_phishing" label="Phishing Technique" prop="phishing_clue">
          <el-input 
            type="textarea" 
            :rows="4" 
            v-model="currentEmail.phishing_clue" 
            placeholder="Please describe the phishing technique characteristics of this email for display to players at the end of the game"
          ></el-input>
        </el-form-item>
      </el-form>
      <template #footer>
        <div class="dialog-footer">
          <el-button @click="dialogVisible = false">Cancel</el-button>
          <el-button type="primary" @click="handleConfirm" :loading="submitting">
            {{ isEdit ? 'Save Changes' : 'Create Email' }}
          </el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, onMounted, computed, reactive, nextTick } from 'vue';
import { useRoute, useRouter } from 'vue-router';
import { useAdminStore } from '@/stores/admin';
import { ElMessage, ElMessageBox } from 'element-plus';
import { WarningFilled } from '@element-plus/icons-vue';
import { Ckeditor } from '@ckeditor/ckeditor5-vue';
import ClassicEditor from '@ckeditor/ckeditor5-build-classic';
import http from '@/utils/http'; // Import our configured axios instance
import { API_BASE_URL } from '@/utils/config'

// Custom Upload Adapter Plugin
function MyCustomUploadAdapterPlugin(editor) {
  editor.plugins.get('FileRepository').createUploadAdapter = (loader) => {
    return new MyUploadAdapter(loader);
  };
}

class MyUploadAdapter {
  constructor(loader) {
    this.loader = loader;
  }

  upload() {
    return this.loader.file.then(file => new Promise((resolve, reject) => {
      const formData = new FormData();
      formData.append('file', file);

      console.log('Starting custom upload for file:', file.name);

      http.post('/api/admin/upload-image', formData, {
        headers: {
          'Content-Type': 'multipart/form-data'
        }
      }).then(response => {
        if (response.data && response.data.url) {
          // Return the full URL to the editor
          const fullUrl = new URL(response.data.url, API_BASE_URL).href;
          console.log('Custom upload successful, full file URL:', fullUrl);
          resolve({
            default: fullUrl
          });
        } else {
          console.error('Custom upload failed: Invalid response format.');
          reject('Upload failed: Invalid response format.');
        }
      }).catch(error => {
        console.error('Custom upload failed:', error);
        reject('Upload failed');
      });
    }));
  }

  abort() {
    // This method is called when the upload is aborted.
    console.log('Custom upload aborted.');
  }
}

const editor = ClassicEditor;
const editorConfig = reactive({
  toolbar: [
    'heading', '|', 'bold', 'italic', 'link', 'bulletedList', 'numberedList', '|',
    'outdent', 'indent', '|', 'imageUpload', 'blockQuote', 'insertTable', 'undo', 'redo'
  ],
  table: {
    contentToolbar: [ 'tableColumn', 'tableRow', 'mergeTableCells' ]
  },
  // Remove simpleUpload config and use our custom adapter
  extraPlugins: [MyCustomUploadAdapterPlugin],
});

const route = useRoute();
const router = useRouter();
const adminStore = useAdminStore();

const levelId = computed(() => route.params.levelId);
const emails = ref([]);
const loading = ref(true);
const submitting = ref(false);
const searchQuery = ref('');
const levelName = ref('');

const dialogVisible = ref(false);
const isEdit = ref(false);
const currentEmail = ref({});
const emailForm = ref(null);
const editorVisible = ref(false);

// Form validation rules
const formRules = {
  sender: [
    { required: true, message: 'Please enter sender', trigger: 'blur' },
    { type: 'email', message: 'Please enter a valid email address', trigger: 'blur' }
  ],
  subject: [
    { required: true, message: 'Please enter email subject', trigger: 'blur' }
  ],
  content: [
    { required: true, message: 'Please enter email content', trigger: 'blur' }
  ],
  phishing_clue: [
    { required: true, message: 'Please enter phishing technique', trigger: 'blur' }
  ]
};

// Computed property: Filtered email list
const filteredEmails = computed(() => {
  if (!searchQuery.value) return emails.value;
  
  const query = searchQuery.value.toLowerCase();
  return emails.value.filter(email => 
    email.subject.toLowerCase().includes(query) || 
    email.sender.toLowerCase().includes(query)
  );
});

// Calculate phishing and normal email counts
const phishingCount = computed(() => emails.value.filter(email => email.is_phishing).length);
const normalCount = computed(() => emails.value.filter(email => !email.is_phishing).length);

// Return to level management page
const goBack = () => {
  router.push({ name: 'AdminLevels' });
};

const resetCurrentEmail = () => {
  currentEmail.value = {
    level_id: parseInt(levelId.value, 10),
    sender: '',
    subject: '',
    content: '',
    is_phishing: false,
    phishing_clue: ''
  };
};

const fetchLevelInfo = async () => {
  try {
    const response = await adminStore.fetchLevels();
    if (response.success && response.levels) {
      const level = response.levels.find(l => l.id === parseInt(levelId.value));
      if (level) {
        levelName.value = level.name;
      } else {
        levelName.value = `Level ${levelId.value}`;
      }
    }
  } catch (error) {
    console.error('Failed to fetch level info:', error);
    levelName.value = `Level ${levelId.value}`;
  }
};

const fetchEmails = async () => {
  loading.value = true;
  try {
    const result = await adminStore.fetchLevelEmails(levelId.value);
    emails.value = Array.isArray(result) ? result : [];
  } catch (error) {
    ElMessage.error('Failed to fetch email list');
    emails.value = [];
  } finally {
    loading.value = false;
  }
};

const openEmailDialog = (email = null) => {
  if (email) {
    isEdit.value = true;
    currentEmail.value = { ...email };
  } else {
    isEdit.value = false;
    resetCurrentEmail();
  }
  
  dialogVisible.value = true;
  // Use nextTick to ensure the dialog's DOM is ready before rendering the editor
  nextTick(() => {
    editorVisible.value = true;
  });
};

const onDialogClose = () => {
  dialogVisible.value = false;
  editorVisible.value = false; // Hide editor to ensure it's re-created next time
};

const onEditorReady = (editor) => {
  console.log('CKEditor is ready.', editor);
  // You can add more detailed event listeners here if needed
  editor.plugins.get('FileRepository').on('createUploadAdapter', (evt) => {
    const adapter = evt.adapter;
    adapter.on('uploadComplete', (evt, { data }) => {
      console.log('Upload complete:', data);
    });
    adapter.on('uploadAbort', (evt, { data }) => {
      console.error('Upload aborted:', data);
    });
  });
};

const handleConfirm = async () => {
  if (!emailForm.value) return;
  
  try {
    await emailForm.value.validate();
    submitting.value = true;
    
    // Ensure phishing email has a phishing clue
    if (currentEmail.value.is_phishing && !currentEmail.value.phishing_clue) {
      ElMessage.warning('Please add a phishing technique clue for phishing emails');
      return;
    }
    
    if (isEdit.value) {
      await adminStore.updateEmail(currentEmail.value.id, currentEmail.value);
      ElMessage.success('Email updated successfully');
    } else {
      await adminStore.createEmail(currentEmail.value);
      ElMessage.success('Email created successfully');
    }
    
    dialogVisible.value = false;
    await fetchEmails();
  } catch (error) {
    // Enhanced error logging
    console.error('Email operation failed. Full error object:', error);
    if (error.response) {
      console.error('Error response data:', error.response.data);
      console.error('Error response status:', error.response.status);
      console.error('Error response headers:', error.response.headers);
    } else if (error.request) {
      console.error('Error request data:', error.request);
    } else {
      console.error('Error message:', error.message);
    }
    ElMessage.error('Operation failed: ' + (error.response?.data?.detail || error.message || 'Unknown error'));
  } finally {
    submitting.value = false;
  }
};

const handleDelete = async (emailId) => {
  try {
    await ElMessageBox.confirm('Are you sure you want to delete this email? This action cannot be undone.', 'Warning', {
      confirmButtonText: 'Confirm Delete',
      cancelButtonText: 'Cancel',
      type: 'warning',
      confirmButtonClass: 'el-button--danger'
    });
    
    loading.value = true;
    await adminStore.deleteEmail(emailId);
    ElMessage.success('Email deleted successfully');
    await fetchEmails();
  } catch (error) {
    if (error !== 'cancel') {
      console.error('Deletion failed:', error);
      ElMessage.error('Deletion failed: ' + (error.response?.data?.detail || error.message || 'Unknown error'));
    }
  } finally {
    loading.value = false;
  }
};

onMounted(async () => {
  await fetchLevelInfo();
  await fetchEmails();
});
</script>

<style scoped>
.email-management {
  padding: 20px;
}

.email-management-content {
  margin-top: 20px;
}

.top-actions {
  display: flex;
  justify-content: space-between;
  margin-bottom: 20px;
}

.search-input {
  width: 300px;
}

.email-table-card {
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

.email-stats {
  display: flex;
  gap: 10px;
}

.email-subject {
  display: flex;
  align-items: center;
  gap: 5px;
}

.warning-icon {
  font-size: 16px;
}

.dialog-footer {
  display: flex;
  justify-content: flex-end;
}

.editor-container {
  border: 1px solid #dcdfe6;
  border-radius: 4px;
}

:deep(.ck-editor__editable) {
  min-height: 250px;
}
</style>