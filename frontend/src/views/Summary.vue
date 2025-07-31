<template>
  <div class="summary-container">
    <div class="summary-card">
      <h1 class="summary-title">Eagle Eye - Challenge Summary</h1>
      
      <p class="summary-thankyou">Thank you for participating in the challenge! We hope this experience helps you better identify phishing emails in cyberspace.</p>
      
      <div v-if="loading" class="loading-spinner" v-loading="loading"></div>
      
      <el-alert v-if="error" :title="error" type="error" show-icon :closable="false" />
      
      <div v-if="summary && !loading" class="summary-content">
        <el-row :gutter="20" class="overall-stats">
          <el-col :span="8">
            <div class="stat-item">
              <div class="stat-value">{{ summary.total_correct }}</div>
              <div class="stat-label">Total Correct</div>
            </div>
          </el-col>
          <el-col :span="8">
            <div class="stat-item">
              <div class="stat-value">{{ summary.total_played }}</div>
              <div class="stat-label">Total Judgments</div>
            </div>
          </el-col>
          <el-col :span="8">
            <div class="stat-item">
              <div class="stat-value primary">{{ accuracy }}%</div>
              <div class="stat-label">Overall Accuracy</div>
            </div>
          </el-col>
        </el-row>
        
        <h2 class="level-title">Level Performance</h2>
        <el-table :data="summary.level_records" class="level-table" stripe>
          <el-table-column prop="level_name" label="Level Name" min-width="150"></el-table-column>
          <el-table-column prop="correct_count" label="Correct" width="100" align="center"></el-table-column>
          <el-table-column prop="total_count" label="Total" width="100" align="center"></el-table-column>
          <el-table-column label="Accuracy" width="120" align="center">
            <template #default="scope">
              <span>{{ calculateLevelAccuracy(scope.row.correct_count, scope.row.total_count) }}%</span>
            </template>
          </el-table-column>
        </el-table>
      </div>

      <div class="summary-actions">
        <el-button type="primary" @click="playAgain">Play Again</el-button>
        <el-button @click="goHome">Back to Home</el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, computed } from 'vue';
import { useRouter } from 'vue-router';
import { useGameStore } from '@/stores/game';
import { ElMessage } from 'element-plus';

const router = useRouter();
const gameStore = useGameStore();

const summary = computed(() => gameStore.summary);
const loading = computed(() => gameStore.loading);
const error = computed(() => gameStore.error);

const accuracy = computed(() => {
  if (!summary.value || summary.value.total_played === 0) {
    return 0;
  }
  return ((summary.value.total_correct / summary.value.total_played) * 100).toFixed(0);
});

const calculateLevelAccuracy = (correct, total) => {
  if (total === 0) return 0;
  return ((correct / total) * 100).toFixed(0);
};

onMounted(async () => {
  const { success, message } = await gameStore.fetchGameSummary();
  if (!success) {
    ElMessage.error(message);
  }
});

const playAgain = () => {
  router.push('/game/levels');
};

const goHome = () => {
  router.push('/');
};
</script>

<style scoped>
.summary-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: calc(100vh - 60px); /* Subtract header height */
  background-color: #f5f7fa;
  padding: 20px;
}

.summary-card {
  max-width: 800px;
  width: 100%;
  background: #fff;
  padding: 40px;
  border-radius: 8px;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
  text-align: center;
}

.summary-title {
  font-size: 28px;
  font-weight: bold;
  margin-bottom: 16px;
}

.summary-thankyou {
  font-size: 16px;
  color: #606266;
  margin-bottom: 32px;
}

.loading-spinner {
  height: 200px;
}

.overall-stats {
  margin-bottom: 32px;
}

.stat-item {
  padding: 20px;
  background-color: #fafafa;
  border-radius: 4px;
}

.stat-value {
  font-size: 36px;
  font-weight: bold;
  color: #303133;
}

.stat-value.primary {
  color: #409eff;
}

.stat-label {
  font-size: 14px;
  color: #909399;
}

.level-title {
  font-size: 20px;
  margin-bottom: 16px;
  border-top: 1px solid #e4e7ed;
  padding-top: 32px;
}

.level-table {
  margin-bottom: 32px;
}

.summary-actions {
  display: flex;
  justify-content: center;
  gap: 16px;
}
</style> 