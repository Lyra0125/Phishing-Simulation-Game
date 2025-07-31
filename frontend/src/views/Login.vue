<template>
  <div class="login-container">
    <div class="login-card">
      <h2 class="title">{{ $t('auth.login') }}</h2>
      <el-form
        ref="loginFormRef"
        :model="loginForm"
        :rules="rules"
        label-position="top"
        @submit.prevent="handleLogin"
      >
        <el-form-item :label="$t('auth.username')" prop="username">
          <el-input v-model="loginForm.username" :placeholder="$t('auth.enterUsername')" />
        </el-form-item>
        
        <el-form-item :label="$t('auth.password')" prop="password">
          <el-input
            v-model="loginForm.password"
            type="password"
            :placeholder="$t('auth.enterPassword')"
            show-password
          />
        </el-form-item>
        
        <div class="form-actions">
          <el-button
            type="primary"
            :loading="loading"
            @click="handleLogin"
            class="login-button pulse-button"
          >
            {{ $t('auth.login') }}
          </el-button>
        </div>
      </el-form>
      
      <div class="form-footer">
        <p>
          {{ $t('auth.noAccount') }}
          <router-link to="/register" class="animated-link">{{ $t('auth.registerNow') }}</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useAuthStore } from '@/stores/auth'
import { useI18n } from 'vue-i18n'

export default {
  name: 'LoginView',
  
  setup() {
    const router = useRouter()
    const route = useRoute()
    const authStore = useAuthStore()
    const { t } = useI18n()
    const loginFormRef = ref(null)
    const loading = ref(false)
    
    // Login form data
    const loginForm = reactive({
      username: '',
      password: ''
    })
    
    // Form validation rules
    const rules = reactive({
      username: [
        { required: true, message: t('auth.usernameRequired'), trigger: 'blur' },
        { min: 3, max: 20, message: t('auth.usernameLength'), trigger: 'blur' }
      ],
      password: [
        { required: true, message: t('auth.passwordRequired'), trigger: 'blur' },
        { min: 6, max: 20, message: t('auth.passwordLength'), trigger: 'blur' }
      ]
    })
    
    // Login handler function
    const handleLogin = async () => {
      // Form validation
      if (!loginFormRef.value) return
      
      await loginFormRef.value.validate(async (valid) => {
        if (valid) {
          loading.value = true
          
          try {
            // Call login API
            const result = await authStore.login(loginForm.username, loginForm.password)
            
            if (result.success) {
              ElMessage.success(t('auth.loginSuccess'))
              
              // If there's a redirect address, navigate to it
              const redirectPath = route.query.redirect || '/game/levels'
              router.push(redirectPath)
            } else {
              ElMessage.error(result.message)
            }
          } catch (error) {
            console.error('Login failed:', error)
            ElMessage.error(t('auth.loginFailed'))
          } finally {
            loading.value = false
          }
        }
      })
    }
    
    return {
      loginFormRef,
      loginForm,
      rules,
      loading,
      handleLogin
    }
  }
}
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: transparent;
  position: relative;
  overflow: hidden;
  z-index: 1;
}

.login-card {
  width: 400px;
  padding: 30px;
  background-color: #fff;
  border-radius: 8px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
  position: relative;
  z-index: 2;
  animation: fadeInUp 0.8s ease-out;
}

@keyframes fadeInUp {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.title {
  text-align: center;
  margin-bottom: 30px;
  color: #303133;
  position: relative;
}

.title::after {
  content: '';
  position: absolute;
  bottom: -10px;
  left: 50%;
  transform: translateX(-50%);
  width: 80px;
  height: 3px;
  background-color: #409eff;
  animation: expandWidth 1s ease-out forwards;
}

@keyframes expandWidth {
  from { width: 0; }
  to { width: 80px; }
}

.form-actions {
  margin-top: 20px;
}

.login-button {
  width: 100%;
  position: relative;
  overflow: hidden;
  transition: all 0.3s ease;
}

.pulse-button {
  animation: pulse 2s infinite;
  box-shadow: 0 0 0 rgba(64, 158, 255, 0.4);
}

@keyframes pulse {
  0% {
    box-shadow: 0 0 0 0 rgba(64, 158, 255, 0.4);
    transform: scale(1);
  }
  70% {
    box-shadow: 0 0 0 10px rgba(64, 158, 255, 0);
    transform: scale(1.02);
  }
  100% {
    box-shadow: 0 0 0 0 rgba(64, 158, 255, 0);
    transform: scale(1);
  }
}

.form-footer {
  margin-top: 20px;
  text-align: center;
  font-size: 14px;
  color: #606266;
}

.animated-link {
  color: #409eff;
  text-decoration: none;
  position: relative;
  transition: all 0.3s ease;
}

.animated-link::after {
  content: '';
  position: absolute;
  bottom: -2px;
  left: 0;
  width: 0;
  height: 2px;
  background-color: #409eff;
  transition: width 0.3s ease;
}

.animated-link:hover::after {
  width: 100%;
}

.animated-link:hover {
  color: #66b1ff;
}

.language-select {
  margin-top: 15px;
  display: flex;
  justify-content: center;
}
</style> 