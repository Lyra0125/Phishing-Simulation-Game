<template>
  <div class="i18n-demo-container">
    <h2>{{ $t('app.name') }}</h2>
    
    <div class="language-switcher-container">
      <language-switcher />
    </div>
    
    <el-card class="demo-card">
      <template #header>
        <div class="card-header">
          <h3>{{ $t('navbar.language') }} {{ currentLanguage === 'zh' ? $t('navbar.chinese') : $t('navbar.english') }}</h3>
        </div>
      </template>
      
      <div class="demo-content">
        <h4>{{ $t('common.success') }}</h4>
        <el-alert :title="$t('common.success')" type="success" :closable="false" show-icon></el-alert>
        
        <h4 class="mt-20">{{ $t('common.error') }}</h4>
        <el-alert :title="$t('common.error')" type="error" :closable="false" show-icon></el-alert>
        
        <h4 class="mt-20">{{ $t('common.warning') }}</h4>
        <el-alert :title="$t('common.warning')" type="warning" :closable="false" show-icon></el-alert>
        
        <h4 class="mt-20">{{ $t('auth.login') }}</h4>
        <el-button type="primary">{{ $t('auth.login') }}</el-button>
        
        <h4 class="mt-20">{{ $t('auth.register') }}</h4>
        <el-button type="success">{{ $t('auth.register') }}</el-button>
      </div>
    </el-card>
  </div>
</template>

<script setup>
import { computed } from 'vue';
import { useI18n } from 'vue-i18n';
import LanguageSwitcher from '@/components/LanguageSwitcher.vue';

const i18n = useI18n();
const currentLanguage = computed(() => i18n.locale.value);
</script>

<style scoped>
.i18n-demo-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
}

.language-switcher-container {
  display: flex;
  justify-content: flex-end;
  margin-bottom: 20px;
}

.demo-card {
  margin-top: 20px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.demo-content {
  padding: 10px;
}

.mt-20 {
  margin-top: 20px;
}
</style> 