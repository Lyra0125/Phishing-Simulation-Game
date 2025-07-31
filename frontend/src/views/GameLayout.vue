<template>
  <div class="game-layout">
    <el-container>
      <el-header height="60px">
        <div class="header-content">
          <div class="logo">
            <h2>{{ $t('app.name') }}</h2>
          </div>
          <div class="user-info">
            <span v-if="user">{{ user.username }}</span>
            <el-dropdown @command="handleCommand">
              <el-button icon="el-icon-setting" circle></el-button>
              <template #dropdown>
                <el-dropdown-menu>
                  <el-dropdown-item command="summary">{{ $t('game.summary') }}</el-dropdown-item>
                  <el-dropdown-item command="logout">{{ $t('auth.logout') }}</el-dropdown-item>
                  <el-dropdown-item v-if="isAdmin" command="admin">{{ $t('admin.dashboard') }}</el-dropdown-item>
                </el-dropdown-menu>
              </template>
            </el-dropdown>
          </div>
        </div>
      </el-header>
      
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </div>
</template>

<script>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessageBox } from 'element-plus'
import { useAuthStore } from '@/stores/auth'
import { useI18n } from 'vue-i18n'

export default {
  name: 'GameLayout',
  
  setup() {
    const router = useRouter()
    const authStore = useAuthStore()
    const { t } = useI18n()
    
    // 获取当前用户
    const user = computed(() => authStore.getUser)
    
    // 判断是否为管理员
    const isAdmin = computed(() => authStore.isAdmin)
    
    // 下拉菜单命令处理
    const handleCommand = (command) => {
      switch (command) {
        case 'summary':
          router.push('/summary')
          break
        case 'admin':
          router.push('/admin')
          break
        case 'logout':
          ElMessageBox.confirm(t('auth.confirmLogout'), t('common.confirm'), {
            confirmButtonText: t('common.confirm'),
            cancelButtonText: t('common.cancel'),
            type: 'warning'
          }).then(() => {
            authStore.logout()
            router.push('/')
          }).catch(() => {})
          break
      }
    }
    
    return {
      user,
      isAdmin,
      handleCommand
    }
  }
}
</script>

<style scoped>
.game-layout {
  height: 100vh;
}

.el-container {
  height: 100%;
}

.el-header {
  background-color: #409eff;
  color: #fff;
  line-height: 60px;
  padding: 0 20px;
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.logo h2 {
  margin: 0;
  font-size: 20px;
}

.user-info {
  display: flex;
  align-items: center;
}

.user-info span {
  margin-right: 15px;
}

.el-main {
  padding: 20px;
  background-color: #f5f7fa;
  overflow-y: auto;
}
</style> 