<template>
  <el-dropdown @command="handleLanguageChange">
    <span class="language-dropdown">
      {{ $t('navbar.language') }} <i class="el-icon-arrow-down"></i>
    </span>
    <template #dropdown>
      <el-dropdown-menu>
        <el-dropdown-item command="zh">{{ $t('navbar.chinese') }}</el-dropdown-item>
        <el-dropdown-item command="en">{{ $t('navbar.english') }}</el-dropdown-item>
      </el-dropdown-menu>
    </template>
  </el-dropdown>
</template>

<script setup>
import { useI18n } from 'vue-i18n';
import { setLanguage } from '@/i18n';
import { ElMessage } from 'element-plus';

const i18n = useI18n();

// 切换语言
const handleLanguageChange = (lang) => {
  setLanguage(lang);
  
  // 刷新页面以应用新语言
  // 这是最简单的方式，确保整个应用使用新语言
  // 在实际应用中，可以考虑不刷新页面的方案
  location.reload();
  
  ElMessage({
    message: lang === 'zh' ? '已切换至中文' : 'Changed to English',
    type: 'success'
  });
};
</script>

<style scoped>
.language-dropdown {
  cursor: pointer;
  display: flex;
  align-items: center;
  color: var(--text-regular);
}

.language-dropdown i {
  margin-left: 5px;
}
</style> 