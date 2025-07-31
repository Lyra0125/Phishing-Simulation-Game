<template>
  <div class="register-container">
    <div class="register-card">
      <h2 class="title">{{ $t('auth.register') }}</h2>
      <el-form
        ref="registerFormRef"
        :model="registerForm"
        :rules="rules"
        label-position="top"
        @submit.prevent="handleRegister"
      >
        <el-form-item :label="$t('auth.username')" prop="username">
          <el-input v-model="registerForm.username" :placeholder="$t('auth.enterUsername')" />
        </el-form-item>
        
        <el-form-item :label="$t('auth.email')" prop="email">
          <el-input v-model="registerForm.email" :placeholder="$t('auth.email')" />
        </el-form-item>
        
        <el-form-item :label="$t('auth.password')" prop="password">
          <el-input
            v-model="registerForm.password"
            type="password"
            :placeholder="$t('auth.enterPassword')"
            show-password
          />
        </el-form-item>
        
        <el-form-item :label="$t('auth.confirmPassword')" prop="confirmPassword">
          <el-input
            v-model="registerForm.confirmPassword"
            type="password"
            :placeholder="$t('auth.confirmPassword')"
            show-password
          />
        </el-form-item>
        
        <div class="form-actions">
          <el-button
            type="primary"
            :loading="loading"
            @click="handleRegister"
            class="register-button"
          >
            {{ $t('auth.register') }}
          </el-button>
        </div>
      </el-form>
      
      <div class="form-footer">
        <p>
          {{ $t('auth.noAccount') }}
          <router-link to="/login">{{ $t('auth.login') }}</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { useAuthStore } from '@/stores/auth'
import { useI18n } from 'vue-i18n'

export default {
  name: 'RegisterView',
  
  setup() {
    const router = useRouter()
    const authStore = useAuthStore()
    const { t } = useI18n()
    const registerFormRef = ref(null)
    const loading = ref(false)
    
    // Registration form data
    const registerForm = reactive({
      username: '',
      email: '',
      password: '',
      confirmPassword: ''
    })
    
    // Password confirmation validation function
    const validatePass2 = (rule, value, callback) => {
      if (value === '') {
        callback(new Error(t('auth.passwordRequired')))
      } else if (value !== registerForm.password) {
        callback(new Error(t('auth.passwordsDoNotMatch')))
      } else {
        callback()
      }
    }
    
    // Form validation rules
    const rules = {
      username: [
        { required: true, message: t('auth.usernameRequired'), trigger: 'blur' },
        { min: 3, max: 20, message: t('auth.usernameLength'), trigger: 'blur' }
      ],
      email: [
        { required: true, message: t('auth.emailRequired'), trigger: 'blur' },
        { type: 'email', message: t('auth.emailInvalid'), trigger: 'blur' }
      ],
      password: [
        { required: true, message: t('auth.passwordRequired'), trigger: 'blur' },
        { min: 6, max: 20, message: t('auth.passwordLength'), trigger: 'blur' }
      ],
      confirmPassword: [
        { required: true, message: t('auth.confirmPasswordRequired'), trigger: 'blur' },
        { validator: validatePass2, trigger: 'blur' }
      ]
    }
    
    // Registration handler function
    const handleRegister = async () => {
      // Form validation
      if (!registerFormRef.value) return
      
      await registerFormRef.value.validate(async (valid) => {
        if (valid) {
          loading.value = true
          
          try {
            // Call registration API
            const result = await authStore.register(
              registerForm.username,
              registerForm.email,
              registerForm.password
            )
            
            if (result.success) {
              ElMessage.success(t('auth.registerSuccess'))
              router.push('/game/levels')
            } else {
              ElMessage.error(result.message)
            }
          } catch (error) {
            console.error('Registration failed:', error)
            ElMessage.error(t('auth.registerFailed'))
          } finally {
            loading.value = false
          }
        }
      })
    }
    
    return {
      registerFormRef,
      registerForm,
      rules,
      loading,
      handleRegister
    }
  }
}
</script>

<style scoped>
.register-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background-color: #f5f7fa;
}

.register-card {
  width: 400px;
  padding: 30px;
  background-color: #fff;
  border-radius: 8px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.title {
  text-align: center;
  margin-bottom: 30px;
  color: #303133;
}

.form-actions {
  margin-top: 20px;
}

.register-button {
  width: 100%;
}

.form-footer {
  margin-top: 20px;
  text-align: center;
  font-size: 14px;
  color: #606266;
}

.form-footer a {
  color: #409eff;
  text-decoration: none;
}

.form-footer a:hover {
  text-decoration: underline;
}
</style> 