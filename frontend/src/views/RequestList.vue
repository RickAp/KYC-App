<template>
  <div>
    <div class="mb-8">
      <h1 class="text-4xl font-bold bg-gradient-to-r from-purple-600 to-blue-600 bg-clip-text text-transparent mb-2">
        Verification Requests
      </h1>
      <p class="text-gray-600">Manage and review all KYC verification requests</p>
    </div>

    <div class="bg-white/80 backdrop-blur-sm rounded-3xl shadow-xl p-6 mb-6 border border-purple-100">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div class="md:col-span-2">
          <label class="block text-sm font-semibold text-gray-700 mb-2">Search by name</label>
          <input
            v-model="searchName"
            type="text"
            placeholder="Search..."
            class="w-full px-4 py-3 border-2 border-gray-200 rounded-2xl focus:ring-2 focus:ring-purple-500 focus:border-transparent transition-all"
          />
        </div>
        <div>
          <label class="block text-sm font-semibold text-gray-700 mb-2">Filter by status</label>
          <select
            v-model="filterStatus"
            class="w-full px-4 py-3 border-2 border-gray-200 rounded-2xl focus:ring-2 focus:ring-purple-500 focus:border-transparent transition-all appearance-none bg-white"
          >
            <option value="">All Statuses</option>
            <option value="pendiente">Pending</option>
            <option value="aprobada">Approved</option>
            <option value="rechazada">Rejected</option>
            <option value="requiere_informacion">Requires Info</option>
          </select>
        </div>
      </div>
      <button
        @click="loadRequests"
        class="mt-4 w-full md:w-auto px-8 py-3 bg-gradient-to-r from-purple-600 to-blue-600 text-white font-semibold rounded-2xl hover:shadow-xl transition-all"
      >
        <svg class="inline w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"/>
        </svg>
        Search
      </button>
    </div>

    <div v-if="loading" class="flex justify-center items-center py-20">
      <div class="relative">
        <div class="w-16 h-16 border-4 border-purple-200 rounded-full"></div>
        <div class="w-16 h-16 border-4 border-purple-600 border-t-transparent rounded-full animate-spin absolute top-0 left-0"></div>
      </div>
    </div>

    <div v-else-if="error" class="bg-red-50 border-2 border-red-200 rounded-3xl p-8 text-center">
      <svg class="w-16 h-16 text-red-400 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/>
      </svg>
      <p class="text-red-600 font-semibold text-lg">{{ error }}</p>
    </div>

    <div v-else class="grid grid-cols-1 gap-4">
      <div
        v-for="request in requests"
        :key="request.id"
        class="bg-white/80 backdrop-blur-sm rounded-3xl shadow-lg hover:shadow-2xl transition-all p-6 border border-purple-100 cursor-pointer group"
        @click="router.push(`/request/${request.id}`)"
      >
        <div class="flex items-start justify-between">
          <div class="flex-1">
            <div class="flex items-center gap-3 mb-3">
              <div class="w-12 h-12 bg-gradient-to-br from-purple-500 to-blue-500 rounded-2xl flex items-center justify-center text-white font-bold text-lg shadow-lg">
                {{ request.full_name.charAt(0).toUpperCase() }}
              </div>
              <div>
                <h3 class="text-xl font-bold text-gray-800 group-hover:text-purple-600 transition-colors">
                  {{ request.full_name }}
                </h3>
                <p class="text-sm text-gray-500">{{ request.email }}</p>
              </div>
            </div>
            
            <div class="grid grid-cols-2 md:grid-cols-4 gap-4 mt-4">
              <div>
                <p class="text-xs text-gray-500 font-semibold uppercase mb-1">Country</p>
                <p class="text-sm font-medium text-gray-800">{{ request.country }}</p>
              </div>
              <div>
                <p class="text-xs text-gray-500 font-semibold uppercase mb-1">Status</p>
                <span :class="getStatusClass(request.status)" class="inline-flex items-center px-3 py-1 rounded-full text-xs font-bold">
                  {{ getStatusLabel(request.status) }}
                </span>
              </div>
              <div>
                <p class="text-xs text-gray-500 font-semibold uppercase mb-1">Risk Level</p>
                <span :class="getRiskClass(request.risk_level)" class="inline-flex items-center px-3 py-1 rounded-full text-xs font-bold">
                  {{ getRiskLabel(request.risk_level) }} ({{ request.risk_score.toFixed(0) }})
                </span>
              </div>
              <div>
                <p class="text-xs text-gray-500 font-semibold uppercase mb-1">Created</p>
                <p class="text-sm font-medium text-gray-800">{{ formatDate(request.created_at) }}</p>
              </div>
            </div>
          </div>
          
          <div class="ml-4">
            <svg class="w-6 h-6 text-gray-400 group-hover:text-purple-600 transition-colors" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5l7 7-7 7"/>
            </svg>
          </div>
        </div>
      </div>
      
      <div v-if="requests.length === 0" class="bg-gray-50 border-2 border-dashed border-gray-300 rounded-3xl p-12 text-center">
        <svg class="w-20 h-20 text-gray-300 mx-auto mb-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/>
        </svg>
        <p class="text-gray-500 text-lg font-medium">No requests found</p>
        <p class="text-gray-400 text-sm mt-2">Try adjusting your filters or create a new request</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { verificationApi } from '@/services/api'
import type { VerificationRequest } from '@/types'

const router = useRouter()
const requests = ref<VerificationRequest[]>([])
const loading = ref(false)
const error = ref<string | null>(null)
const searchName = ref('')
const filterStatus = ref('')

const loadRequests = async () => {
  loading.value = true
  error.value = null
  
  try {
    const params: { name?: string; status?: string } = {}
    if (searchName.value) params.name = searchName.value
    if (filterStatus.value) params.status = filterStatus.value
    
    requests.value = await verificationApi.getRequests(params)
  } catch (e) {
    error.value = 'Failed to load requests'
    console.error(e)
  } finally {
    loading.value = false
  }
}

const getStatusClass = (status: string) => {
  const classes: Record<string, string> = {
    'pendiente': 'bg-yellow-100 text-yellow-800',
    'aprobada': 'bg-green-100 text-green-800',
    'rechazada': 'bg-red-100 text-red-800',
    'requiere_informacion': 'bg-blue-100 text-blue-800'
  }
  return classes[status] || 'bg-gray-100 text-gray-800'
}

const getStatusLabel = (status: string) => {
  const labels: Record<string, string> = {
    'pendiente': 'Pending',
    'aprobada': 'Approved',
    'rechazada': 'Rejected',
    'requiere_informacion': 'Requires Info'
  }
  return labels[status] || status
}

const getRiskClass = (level: string) => {
  const classes: Record<string, string> = {
    'bajo': 'bg-green-100 text-green-800',
    'medio': 'bg-yellow-100 text-yellow-800',
    'alto': 'bg-red-100 text-red-800'
  }
  return classes[level] || 'bg-gray-100 text-gray-800'
}

const getRiskLabel = (level: string) => {
  const labels: Record<string, string> = {
    'bajo': 'Low',
    'medio': 'Medium',
    'alto': 'High'
  }
  return labels[level] || level
}

const formatDate = (date: string) => {
  return new Date(date).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric'
  })
}

onMounted(() => {
  loadRequests()
})
</script>
