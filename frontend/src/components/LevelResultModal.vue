<template>
  <el-dialog
    :model-value="visible"
    @update:model-value="emit('update:visible', $event)"
    :title="isLastLevel ? $t('levelResult.challengeCompleted') : $t('levelResult.levelCompleted')"
    width="50%"
    :close-on-click-modal="false"
    @closed="close"
  >
    <div>
      <el-result
        :icon="result.correct_count === result.total_count ? 'success' : 'warning'"
        :title="`${$t('levelResult.correctAnswers')} ${result.correct_count} / ${result.total_count}`"
      >
        <template #sub-title>
          <p>{{ $t('levelResult.accuracy') }}: {{ ((result.correct_count / result.total_count) * 100).toFixed(0) }}%</p>
        </template>
      </el-result>

      <div v-if="result.trick_summary" class="trick-summary">
        <h4>{{ $t('levelResult.trickSummary') }}</h4>
        <p>{{ result.trick_summary }}</p>
      </div>

      <div class="results-list">
        <h4>{{ $t('levelResult.detailedResults') }}</h4>
        <el-scrollbar height="200px">
          <ul>
            <li v-for="item in result.results" :key="item.email_id">
              <el-icon :color="item.correct ? '#67C23A' : '#F56C6C'">
                <component :is="item.correct ? 'Check' : 'Close'" />
              </el-icon>
              <span v-if="item.subject">{{ item.subject }}:</span>
              <span v-else>{{ $t('levelResult.emailId') }} {{ item.email_id }}:</span>
              <span v-if="item.correct">{{ $t('levelResult.judgementCorrect') }}</span>
              <span v-else>
                {{ $t('levelResult.judgementIncorrect') }}
                <span v-if="item.is_phishing">{{ $t('levelResult.actuallyPhishing') }}</span>
                <span v-else>{{ $t('levelResult.actuallyLegitimate') }}</span>
              </span>
              <p v-if="!item.correct && item.phishing_clue" class="clue">
                {{ $t('levelResult.hint') }}: {{ item.phishing_clue }}
              </p>
            </li>
          </ul>
        </el-scrollbar>
      </div>
    </div>
    <template #footer>
      <el-button @click="close">{{ $t('levelResult.backToLevels') }}</el-button>
      <el-button v-if="!isLastLevel" type="primary" @click="next">
        {{ $t('levelResult.nextLevel') }}
      </el-button>
      <el-button v-else type="success" @click="viewSummary">
        {{ $t('levelResult.viewSummary') }}
      </el-button>
    </template>
  </el-dialog>
</template>

<script setup>
import { computed } from 'vue';
import { Check, Close } from '@element-plus/icons-vue';
import { useI18n } from 'vue-i18n';

const { t } = useI18n();

const props = defineProps({
  visible: {
    type: Boolean,
    required: true
  },
  result: {
    type: Object,
    required: true
  },
  isLastLevel: {
    type: Boolean,
    default: false
  }
});

const emit = defineEmits(['update:visible', 'nextLevel', 'viewSummary', 'goToLevels', 'closed']);

// When user clicks close button
const close = () => {
  emit('update:visible', false);
  emit('goToLevels'); // Notify parent component to navigate to levels page
};

// Go to next level
const next = () => {
  emit('nextLevel');
};

// View summary
const viewSummary = () => {
  emit('viewSummary');
};
</script>

<style scoped>
.trick-summary {
  background-color: #f4f4f5;
  padding: 10px 20px;
  border-radius: 4px;
  margin: 20px 0;
}
.results-list ul {
  list-style-type: none;
  padding-left: 0;
}
.results-list li {
  margin-bottom: 10px;
  display: flex;
  align-items: center;
  flex-wrap: wrap;
}
.results-list .el-icon {
  margin-right: 8px;
  font-size: 1.2em;
}
.clue {
  font-size: 0.9em;
  color: #909399;
  margin-left: 20px;
  width: 100%;
}
</style> 