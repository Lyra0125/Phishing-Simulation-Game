import axios from 'axios'
import router from '@/router'

// Create axios instance
const http = axios.create({
  baseURL: process.env.VUE_APP_API_URL || 'http://localhost:8000',
  timeout: 10000
})

// Request interceptor
http.interceptors.request.use(
  (config) => {
    // Get token from localStorage
    const token = localStorage.getItem('token')
    
    // If token exists, add to request headers
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    
    // Log request for debugging
    console.log(`Sending request: ${config.method.toUpperCase()} ${config.url}`)
    
    return config
  },
  (error) => {
    console.error('Request error:', error)
    return Promise.reject(error)
  }
)

// Response interceptor
http.interceptors.response.use(
  (response) => {
    // Log response for debugging
    console.log(`Received response: ${response.config.method.toUpperCase()} ${response.config.url} - Status: ${response.status}`)
    
    return response
  },
  (error) => {
    if (error.response) {
      console.error(`Request failed: ${error.response.config.method.toUpperCase()} ${error.response.config.url} - Status: ${error.response.status}`)
      console.error('Error details:', error.response.data)
      
      // Handle different HTTP errors
      if (error.response.status === 401) {
        // Unauthorized error handling
        console.log('User not authenticated, clearing auth info and redirecting to login page')
        // Clear local token
        localStorage.removeItem('token')
        
        // If not on login page, redirect to login page
        if (router.currentRoute.value.path !== '/login') {
          router.push('/login')
        }
      }
    }
    
    return Promise.reject(error)
  }
)

export default http 