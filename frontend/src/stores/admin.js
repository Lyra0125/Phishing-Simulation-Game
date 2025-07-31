import { defineStore } from 'pinia'
import http from '@/utils/http'
import { useAuthStore } from './auth'

export const useAdminStore = defineStore('admin', {
  state: () => ({
    levels: [],
    emails: [],
    statistics: [],
    overallStats: null,
    loading: false,
    error: null,
    emailStats: []
  }),
  
  actions: {
    // Get all levels (admin view)
    async fetchLevels() {
      try {
        this.loading = true
        this.error = null
        
        const response = await http.get('/api/admin/levels')
        this.levels = response.data
        
        return { success: true, levels: this.levels, data: response.data }
      } catch (error) {
        console.error('Failed to fetch levels:', error)
        this.error = error.response?.data?.detail || 'Failed to fetch levels'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    // Create new level
    async createLevel(levelData) {
      try {
        this.loading = true
        this.error = null
        
        const response = await http.post('/api/admin/levels', levelData)
        this.levels.push(response.data)
        
        return { success: true, data: response.data }
      } catch (error) {
        console.error('Failed to create level:', error)
        this.error = error.response?.data?.detail || 'Failed to create level'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    // Update level
    async updateLevel(levelData) {
      try {
        this.loading = true
        this.error = null
        
        const response = await http.put(`/api/admin/levels/${levelData.id}`, levelData)
        const index = this.levels.findIndex(l => l.id === levelData.id)
        if (index !== -1) {
          this.levels[index] = response.data
        }
        
        return { success: true, data: response.data }
      } catch (error) {
        console.error('Failed to update level:', error)
        this.error = error.response?.data?.detail || 'Failed to update level'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    // Delete level
    async deleteLevel(levelId) {
      try {
        this.loading = true
        this.error = null
        
        await http.delete(`/api/admin/levels/${levelId}`)
        this.levels = this.levels.filter(l => l.id !== levelId)
        
        return { success: true }
      } catch (error) {
        console.error('Failed to delete level:', error)
        this.error = error.response?.data?.detail || 'Failed to delete level'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    // Get all emails under a level
    async fetchLevelEmails(levelId) {
      try {
        this.loading = true
        this.error = null
        
        const response = await http.get(`/api/admin/levels/${levelId}/emails`)
        this.emails = response.data || []
        
        return this.emails
      } catch (error) {
        console.error('Failed to fetch emails:', error)
        this.error = error.response?.data?.detail || 'Failed to fetch emails'
        this.emails = []
        return []
      } finally {
        this.loading = false
      }
    },
    
    // Create new email
    async createEmail(emailData) {
      try {
        this.loading = true
        this.error = null
        
        const response = await http.post('/api/admin/emails', emailData)
        
        // Update local email list
        await this.fetchLevelEmails(emailData.level_id)
        
        return { success: true, email: response.data }
      } catch (error) {
        console.error('Failed to create email:', error)
        this.error = error.response?.data?.detail || 'Failed to create email'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    // Update email
    async updateEmail(emailId, emailData) {
      try {
        this.loading = true
        this.error = null
        
        const response = await http.put(`/api/admin/emails/${emailId}`, emailData)
        
        // Update local email list
        const levelId = this.emails.find(email => email.id === emailId)?.level_id
        if (levelId) {
          await this.fetchLevelEmails(levelId)
        }
        
        return { success: true, email: response.data }
      } catch (error) {
        console.error('Failed to update email:', error)
        this.error = error.response?.data?.detail || 'Failed to update email'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    // Delete email
    async deleteEmail(emailId) {
      try {
        this.loading = true
        this.error = null
        
        // Save the level ID of the current email
        const levelId = this.emails.find(email => email.id === emailId)?.level_id
        
        await http.delete(`/api/admin/emails/${emailId}`)
        
        // Update local email list
        if (levelId) {
          await this.fetchLevelEmails(levelId)
        }
        
        return { success: true }
      } catch (error) {
        console.error('Failed to delete email:', error)
        this.error = error.response?.data?.detail || 'Failed to delete email'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    // Get email error rate statistics
    async fetchEmailStatistics() {
      try {
        this.loading = true
        this.error = null
        
        const response = await http.get('/api/admin/statistics/emails')
        this.statistics = response.data || []
        
        return { success: true, statistics: this.statistics }
      } catch (error) {
        console.error('Failed to fetch statistics:', error)
        this.error = error.response?.data?.detail || 'Failed to fetch statistics'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    // Get overall statistics
    async fetchOverallStatistics() {
      try {
        this.loading = true
        this.error = null
        
        const response = await http.get('/api/admin/statistics/overview')
        this.overallStats = response.data
        
        return { success: true, statistics: this.overallStats }
      } catch (error) {
        console.error('Failed to fetch overall statistics:', error)
        this.error = error.response?.data?.detail || 'Failed to fetch overall statistics'
        return { success: false, message: this.error }
      } finally {
        this.loading = false
      }
    },
    
    async fetchEmailStats() {
      this.loading = true;
      this.error = null;
      try {
        const response = await http.get('/api/admin/statistics/emails');
        this.emailStats = response.data || [];
        return { success: true };
      } catch (error) {
        console.error('Failed to fetch email statistics:', error);
        this.error = error.response?.data?.detail || 'Failed to fetch email statistics';
        return { success: false, message: this.error };
      } finally {
        this.loading = false;
      }
    }
  }
}) 