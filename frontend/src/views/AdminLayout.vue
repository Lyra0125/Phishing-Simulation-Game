<template>
  <div class="admin-layout">
    <el-container>
      <el-aside width="200px">
        <div class="logo">
          <h3>Admin Dashboard</h3>
        </div>
        <el-menu
          router
          :default-active="activeMenu"
          class="el-menu-vertical"
          background-color="#304156"
          text-color="#bfcbd9"
          active-text-color="#409eff"
        >
          <el-menu-item index="/admin/levels">
            <el-icon><el-icon-menu></el-icon-menu></el-icon>
            <span>Level Management</span>
          </el-menu-item>
          <el-menu-item index="/admin/statistics">
            <el-icon><el-icon-data-analysis></el-icon-data-analysis></el-icon>
            <span>Statistics</span>
          </el-menu-item>
          <el-menu-item index="/game/levels">
            <el-icon><el-icon-back></el-icon-back></el-icon>
            <span>Back to Game</span>
          </el-menu-item>
        </el-menu>
      </el-aside>
      
      <el-container>
        <el-header height="60px">
          <div class="header-content">
            <div class="breadcrumb">
              <el-breadcrumb separator="/">
                <el-breadcrumb-item :to="{ path: '/admin' }">Admin Dashboard</el-breadcrumb-item>
                <el-breadcrumb-item v-if="currentPath.includes('levels')">Level Management</el-breadcrumb-item>
                <el-breadcrumb-item v-else-if="currentPath.includes('emails')">Email Management</el-breadcrumb-item>
                <el-breadcrumb-item v-else-if="currentPath.includes('statistics')">Statistics</el-breadcrumb-item>
              </el-breadcrumb>
            </div>
            <div class="user-info">
              <span>{{ user?.username }}</span>
              <el-dropdown @command="handleCommand">
                <el-button icon="el-icon-setting" circle></el-button>
                <template #dropdown>
                  <el-dropdown-menu>
                    <el-dropdown-item command="logout">Logout</el-dropdown-item>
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
    </el-container>
  </div>
</template>

<script>
import { computed, ref, watch } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessageBox } from 'element-plus'
import { useAuthStore } from '@/stores/auth'

export default {
  name: 'AdminLayout',
  
  setup() {
    const router = useRouter()
    const route = useRoute()
    const authStore = useAuthStore()
    
    // Get current user
    const user = computed(() => authStore.getUser)
    
    // Get current path
    const currentPath = ref(route.path)
    
    // Get currently active menu
    const activeMenu = computed(() => {
      if (route.path.includes('/admin/emails')) {
        return '/admin/levels'
      }
      return route.path
    })
    
    // Watch for route changes
    watch(() => route.path, (newPath) => {
      currentPath.value = newPath
    })
    
    // Dropdown menu command handler
    const handleCommand = (command) => {
      if (command === 'logout') {
        ElMessageBox.confirm('Are you sure you want to logout?', 'Confirm', {
          confirmButtonText: 'Confirm',
          cancelButtonText: 'Cancel',
          type: 'warning'
        }).then(() => {
          authStore.logout()
          router.push('/')
        }).catch(() => {})
      }
    }
    
    return {
      user,
      currentPath,
      activeMenu,
      handleCommand
    }
  }
}
</script>

<style scoped>
.admin-layout {
  height: 100vh;
}

.el-container {
  height: 100%;
}

.el-aside {
  background-color: #304156;
  color: #bfcbd9;
}

.logo {
  height: 60px;
  display: flex;
  justify-content: center;
  align-items: center;
  color: #fff;
  font-size: 16px;
  background-color: #263445;
}

.logo h3 {
  margin: 0;
}

.el-menu {
  border-right: none;
}

.el-header {
  background-color: #fff;
  color: #303133;
  line-height: 60px;
  box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);
}

.header-content {
  display: flex;
  justify-content: space-between;
  align-items: center;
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