<template>
  <div class="statistics-container">
    <h1 class="page-title">Email Error Rate Statistics</h1>
    <p class="page-description">
      This shows the error rate for each email when players make judgments. Higher error rates indicate that the email design is more deceptive and worth attention.
      This data can help you optimize level design and email content.
    </p>
    
    <div v-if="loading" class="loading-container">
      <el-skeleton :rows="6" animated />
    </div>
    
    <el-alert v-if="error" :title="error" type="error" show-icon :closable="false" style="margin-bottom: 20px;" />
    
    <div v-if="!loading && !error">
      <div class="stats-summary">
        <el-row :gutter="20">
          <el-col :span="8">
            <el-card shadow="hover" class="summary-card">
              <div class="summary-item">
                <div class="summary-icon">
                  <el-icon><DataLine /></el-icon>
                </div>
                <div class="summary-content">
                  <div class="summary-title">Total Emails</div>
                  <div class="summary-value">{{ emailStats.length }}</div>
                </div>
              </div>
            </el-card>
          </el-col>
          
          <el-col :span="8">
            <el-card shadow="hover" class="summary-card">
              <div class="summary-item">
                <div class="summary-icon warning">
                  <el-icon><Warning /></el-icon>
                </div>
                <div class="summary-content">
                  <div class="summary-title">High Error Rate Emails</div>
                  <div class="summary-value">{{ highErrorRateEmails.length }}</div>
                  <div class="summary-subtitle">Error Rate > 50%</div>
                </div>
              </div>
            </el-card>
          </el-col>
          
          <el-col :span="8">
            <el-card shadow="hover" class="summary-card">
              <div class="summary-item">
                <div class="summary-icon success">
                  <el-icon><SuccessFilled /></el-icon>
                </div>
                <div class="summary-content">
                  <div class="summary-title">Low Error Rate Emails</div>
                  <div class="summary-value">{{ lowErrorRateEmails.length }}</div>
                  <div class="summary-subtitle">Error Rate < 20%</div>
                </div>
              </div>
            </el-card>
          </el-col>
        </el-row>
      </div>
      
      <div class="filter-bar">
        <el-input
          v-model="searchQuery"
          placeholder="Search emails..."
          prefix-icon="Search"
          clearable
          style="width: 300px;"
        />
        
        <el-select v-model="typeFilter" placeholder="Email Type" clearable style="width: 150px; margin-left: 10px;">
          <el-option label="All" value="" />
          <el-option label="Phishing" value="phishing" />
          <el-option label="Normal" value="normal" />
        </el-select>
        
        <el-select v-model="sortBy" placeholder="Sort By" style="width: 150px; margin-left: 10px;">
          <el-option label="Error Rate (High to Low)" value="error_rate_desc" />
          <el-option label="Error Rate (Low to High)" value="error_rate_asc" />
          <el-option label="Judgment Count (High to Low)" value="judgement_count_desc" />
        </el-select>
      </div>
      
      <div class="stats-table">
        <el-card>
          <template #header>
            <div class="card-header">
              <h3>Email Error Rate Details</h3>
              <div class="header-actions">
                <el-tooltip content="Refresh Data" placement="top">
                  <el-button circle @click="refreshData" :loading="loading" icon="Refresh"></el-button>
                </el-tooltip>
              </div>
            </div>
          </template>
          
          <el-table 
            :data="filteredEmailStats" 
            style="width: 100%" 
            stripe 
            border
            :row-class-name="tableRowClassName"
            empty-text="No data available, please let players experience the game first"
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
            <el-table-column prop="is_phishing" label="Email Type" width="120" align="center">
              <template #default="scope">
                <el-tag :type="scope.row.is_phishing ? 'danger' : 'success'">
                  {{ scope.row.is_phishing ? 'Phishing' : 'Normal' }}
                </el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="judgement_count" label="Total Judgments" width="120" align="center"></el-table-column>
            <el-table-column prop="error_count" label="Error Count" width="120" align="center"></el-table-column>
            <el-table-column label="Error Rate" width="180" align="center">
              <template #default="scope">
                <div class="error-rate-container">
                  <el-progress 
                    :percentage="scope.row.error_rate" 
                    :color="getErrorRateColor(scope.row.error_rate)"
                    :stroke-width="16"
                    :format="() => scope.row.error_rate.toFixed(2) + '%'"
                  ></el-progress>
                </div>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
        
        <div class="tips-section">
          <el-alert
            title="Data Interpretation Tips"
            type="info"
            description="Emails with high error rates indicate that players find it difficult to make correct judgments, and may need difficulty adjustments or additional hints. Emails with error rates close to 0 may be too easy to identify, consider adding some deception."
            :closable="false"
            show-icon
          />
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue';
import { useAdminStore } from '@/stores/admin';
import { ElMessage } from 'element-plus';
import { DataLine, Warning, SuccessFilled, WarningFilled } from '@element-plus/icons-vue';

const adminStore = useAdminStore();

const emailStats = computed(() => adminStore.emailStats || []);
const loading = computed(() => adminStore.loading);
const error = computed(() => adminStore.error);

const searchQuery = ref('');
const typeFilter = ref('');
const sortBy = ref('error_rate_desc');

// Computed property: High error rate emails
const highErrorRateEmails = computed(() => 
  emailStats.value.filter(email => email.error_rate > 50)
);

// Computed property: Low error rate emails
const lowErrorRateEmails = computed(() => 
  emailStats.value.filter(email => email.error_rate < 20)
);

// Filtered and sorted email list
const filteredEmailStats = computed(() => {
  // 1. Apply search filter
  let filtered = emailStats.value;
  
  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase();
    filtered = filtered.filter(email => 
      email.subject.toLowerCase().includes(query) || 
      email.sender.toLowerCase().includes(query)
    );
  }
  
  // 2. Apply type filter
  if (typeFilter.value === 'phishing') {
    filtered = filtered.filter(email => email.is_phishing);
  } else if (typeFilter.value === 'normal') {
    filtered = filtered.filter(email => !email.is_phishing);
  }
  
  // 3. Apply sorting
  if (sortBy.value === 'error_rate_desc') {
    filtered = [...filtered].sort((a, b) => b.error_rate - a.error_rate);
  } else if (sortBy.value === 'error_rate_asc') {
    filtered = [...filtered].sort((a, b) => a.error_rate - b.error_rate);
  } else if (sortBy.value === 'judgement_count_desc') {
    filtered = [...filtered].sort((a, b) => b.judgement_count - a.judgement_count);
  }
  
  return filtered;
});

// Get error rate color
const getErrorRateColor = (rate) => {
  if (rate > 70) return '#F56C6C'; // High error rate - red
  if (rate > 50) return '#E6A23C'; // Medium high error rate - orange
  if (rate > 30) return '#409EFF'; // Medium error rate - blue
  return '#67C23A'; // Low error rate - green
};

// Table row style
const tableRowClassName = ({ row }) => {
  if (row.error_rate > 70) {
    return 'error-row-high';
  }
  if (row.error_rate > 50) {
    return 'error-row-medium';
  }
  return '';
};

// Refresh data
const refreshData = async () => {
  try {
    const { success, message } = await adminStore.fetchEmailStats();
    if (!success) {
      ElMessage.error(message || 'Failed to get data');
    } else {
      ElMessage.success('Data refreshed');
    }
  } catch (error) {
    ElMessage.error('Error refreshing data');
    console.error('Error refreshing data:', error);
  }
};

onMounted(async () => {
  await refreshData();
});
</script>

<style scoped>
.statistics-container {
  padding: 24px;
}

.page-title {
  font-size: 24px;
  font-weight: bold;
  margin-bottom: 8px;
  color: #303133;
}

.page-description {
  font-size: 14px;
  color: #606266;
  margin-bottom: 24px;
  max-width: 800px;
  line-height: 1.6;
}

.loading-container {
  padding: 20px;
  background-color: #f5f7fa;
  border-radius: 4px;
  margin-bottom: 20px;
}

.stats-summary {
  margin-bottom: 24px;
}

.summary-card {
  height: 100%;
}

.summary-item {
  display: flex;
  align-items: center;
}

.summary-icon {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background-color: #409EFF;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 16px;
  color: white;
  font-size: 24px;
}

.summary-icon.warning {
  background-color: #E6A23C;
}

.summary-icon.success {
  background-color: #67C23A;
}

.summary-content {
  flex: 1;
}

.summary-title {
  font-size: 14px;
  color: #606266;
  margin-bottom: 4px;
}

.summary-value {
  font-size: 24px;
  font-weight: bold;
  color: #303133;
}

.summary-subtitle {
  font-size: 12px;
  color: #909399;
  margin-top: 4px;
}

.filter-bar {
  display: flex;
  margin-bottom: 20px;
}

.stats-table {
  margin-top: 20px;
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

.email-subject {
  display: flex;
  align-items: center;
  gap: 5px;
}

.warning-icon {
  font-size: 16px;
}

.error-rate-container {
  width: 100%;
}

:deep(.el-table .error-row-high) {
  background-color: rgba(245, 108, 108, 0.1) !important;
}

:deep(.el-table .error-row-medium) {
  background-color: rgba(230, 162, 60, 0.1) !important;
}

.tips-section {
  margin-top: 20px;
}
</style>