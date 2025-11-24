<template>
  <div>
    <button
      @click="router.push('/')"
      class="mb-6 flex items-center gap-2 text-gray-600 hover:text-purple-600 transition-colors font-medium"
    >
      <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 19l-7-7 7-7"/>
      </svg>
      Back to List
    </button>

    <div v-if="loading" class="flex justify-center items-center py-20">
      <div class="relative">
        <div class="w-16 h-16 border-4 border-purple-200 rounded-full"></div>
        <div class="w-16 h-16 border-4 border-purple-600 border-t-transparent rounded-full animate-spin absolute top-0 left-0"></div>
      </div>
    </div>

    <div v-else-if="error" class="bg-red-50 border-2 border-red-200 rounded-3xl p-8 text-center">
      <p class="text-red-600 font-semibold">{{ error }}</p>
    </div>

    <div v-else-if="request" class="grid grid-cols-1 lg:grid-cols-3 gap-6">
      <div class="lg:col-span-2 space-y-6">
        <div class="bg-white/80 backdrop-blur-sm rounded-3xl shadow-xl overflow-hidden border border-purple-100">
          <div class="bg-gradient-to-r from-purple-600 to-blue-600 px-8 py-6">
            <div class="flex items-center gap-4">
              <div class="w-16 h-16 bg-white/20 rounded-2xl flex items-center justify-center text-white font-bold text-2xl backdrop-blur-sm">
                {{ request.full_name.charAt(0).toUpperCase() }}
              </div>
              <div>
                <h1 class="text-3xl font-bold text-white">{{ request.full_name }}</h1>
                <p class="text-purple-100 mt-1">Request #{{ request.id }}</p>
              </div>
            </div>
          </div>

          <div class="p-8 space-y-6">
            <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <p class="text-xs text-gray-500 font-semibold uppercase mb-2">Email Address</p>
                <p class="text-gray-800 font-medium">{{ request.email }}</p>
              </div>
              <div>
                <p class="text-xs text-gray-500 font-semibold uppercase mb-2">Phone Number</p>
                <p class="text-gray-800 font-medium">{{ request.phone }}</p>
              </div>
              <div>
                <p class="text-xs text-gray-500 font-semibold uppercase mb-2">Country</p>
                <p class="text-gray-800 font-medium">{{ request.country }}</p>
              </div>
              <div>
                <p class="text-xs text-gray-500 font-semibold uppercase mb-2">Document Type</p>
                <p class="text-gray-800 font-medium">{{ request.document_type }}</p>
              </div>
              <div class="md:col-span-2">
                <p class="text-xs text-gray-500 font-semibold uppercase mb-2">Document Number</p>
                <p class="text-gray-800 font-medium font-mono bg-gray-50 px-4 py-2 rounded-xl inline-block">{{ request.document_number }}</p>
              </div>
            </div>

            <div class="border-t border-gray-200 pt-6">
              <p class="text-xs text-gray-500 font-semibold uppercase mb-4">Documents</p>
              <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div class="bg-gray-50 rounded-2xl p-4">
                  <p class="text-sm font-semibold text-gray-700 mb-2">Document Image</p>
                  <a v-if="request.document_url" :href="request.document_url" target="_blank" class="text-purple-600 hover:text-purple-700 text-sm flex items-center gap-2">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/>
                    </svg>
                    View Document
                  </a>
                  <span v-else class="text-gray-400 text-sm">Not provided</span>
                </div>
                <div class="bg-gray-50 rounded-2xl p-4">
                  <p class="text-sm font-semibold text-gray-700 mb-2">Selfie Image</p>
                  <a v-if="request.selfie_url" :href="request.selfie_url" target="_blank" class="text-purple-600 hover:text-purple-700 text-sm flex items-center gap-2">
                    <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M10 6H6a2 2 0 00-2 2v10a2 2 0 002 2h10a2 2 0 002-2v-4M14 4h6m0 0v6m0-6L10 14"/>
                    </svg>
                    View Selfie
                  </a>
                  <span v-else class="text-gray-400 text-sm">Not provided</span>
                </div>
              </div>
            </div>

            <div class="border-t border-gray-200 pt-6">
              <div class="grid grid-cols-2 gap-4">
                <div>
                  <p class="text-xs text-gray-500 font-semibold uppercase mb-2">Created At</p>
                  <p class="text-gray-800 font-medium">{{ formatDate(request.created_at) }}</p>
                </div>
                <div>
                  <p class="text-xs text-gray-500 font-semibold uppercase mb-2">Updated At</p>
                  <p class="text-gray-800 font-medium">{{ formatDate(request.updated_at) }}</p>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="lg:col-span-1 space-y-6">
        <div class="bg-white/80 backdrop-blur-sm rounded-3xl shadow-xl overflow-hidden border border-purple-100">
          <div class="bg-gradient-to-br from-purple-600 to-blue-600 px-6 py-4">
            <h3 class="text-lg font-bold text-white">Risk Assessment</h3>
          </div>
          <div class="p-6 text-center">
            <div class="relative inline-flex items-center justify-center mb-4">
              <svg class="w-32 h-32 transform -rotate-90">
                <circle cx="64" cy="64" r="56" stroke="currentColor" stroke-width="8" fill="none" class="text-gray-200" />
                <circle
                  cx="64"
                  cy="64"
                  r="56"
                  stroke="currentColor"
                  stroke-width="8"
                  fill="none"
                  :class="getRiskScoreColor(request.risk_score)"
                  :stroke-dasharray="circumference"
                  :stroke-dashoffset="dashOffset"
                  stroke-linecap="round"
                />
              </svg>
              <div class="absolute">
                <div :class="getRiskScoreColor(request.risk_score)" class="text-4xl font-bold">
                  {{ request.risk_score.toFixed(0) }}
                </div>
                <div class="text-xs text-gray-500 font-semibold">RISK SCORE</div>
              </div>
            </div>
            <div class="mt-6">
              <span :class="getRiskLevelClass(request.risk_level)" class="inline-flex items-center px-6 py-2 rounded-full text-sm font-bold shadow-lg">
                {{ getRiskLabel(request.risk_level) }} Risk
              </span>
            </div>
          </div>
        </div>

        <div class="bg-white/80 backdrop-blur-sm rounded-3xl shadow-xl overflow-hidden border border-purple-100">
          <div class="bg-gradient-to-br from-purple-600 to-blue-600 px-6 py-4">
            <h3 class="text-lg font-bold text-white">Update Status</h3>
          </div>
          <div class="p-6 space-y-4">
            <div>
              <label class="block text-sm font-semibold text-gray-700 mb-2">Current Status</label>
              <span :class="getStatusClass(request.status)" class="inline-flex items-center px-4 py-2 rounded-full text-sm font-bold">
                {{ getStatusLabel(request.status) }}
              </span>
            </div>
            
            <div>
              <label class="block text-sm font-semibold text-gray-700 mb-2">New Status</label>
              <select
                v-model="newStatus"
                class="w-full px-4 py-3 border-2 border-gray-200 rounded-2xl focus:ring-2 focus:ring-purple-500 focus:border-transparent transition-all appearance-none bg-white"
              >
                <option value="pendiente">Pending</option>
                <option value="aprobada">Approved</option>
                <option value="rechazada">Rejected</option>
                <option value="requiere_informacion">Requires Info</option>
              </select>
            </div>

            <button
              @click="updateStatus"
              :disabled="updating || newStatus === request.status"
              class="w-full px-6 py-3 bg-gradient-to-r from-purple-600 to-blue-600 text-white font-semibold rounded-2xl hover:shadow-xl transition-all disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <span v-if="!updating">Update Status</span>
              <span v-else class="flex items-center justify-center">
                <svg class="animate-spin h-5 w-5 mr-2" fill="none" viewBox="0 0 24 24">
                  <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                  <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                </svg>
                Updating...
              </span>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { verificationApi } from '@/services/api'
import { useToast } from '@/composables/useToast'
import type { VerificationRequest } from '@/types'

const route = useRoute()
const router = useRouter()
const { success, error: showError } = useToast()

const request = ref<VerificationRequest | null>(null)
const loading = ref(false)
const error = ref<string | null>(null)
const newStatus = ref('')
const updating = ref(false)

const circumference = 2 * Math.PI * 56
const dashOffset = computed(() => {
  if (!request.value) return circumference
  const progress = request.value.risk_score / 100
  return circumference * (1 - progress)
})

const loadRequest = async () => {
  loading.value = true
  error.value = null
  
  try {
    const id = parseInt(route.params.id as string)
    request.value = await verificationApi.getRequest(id)
    newStatus.value = request.value.status
  } catch (e) {
    error.value = 'Failed to load request'
    console.error(e)
  } finally {
    loading.value = false
  }
}

const updateStatus = async () => {
  if (!request.value) return
  
  updating.value = true
  
  try {
    request.value = await verificationApi.updateStatus(request.value.id, newStatus.value)
    success('Status updated successfully!')
  } catch (e: any) {
    showError(e.response?.data?.detail || 'Failed to update status')
    console.error(e)
  } finally {
    updating.value = false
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

const getRiskLevelClass = (level: string) => {
  const classes: Record<string, string> = {
    'bajo': 'bg-green-500 text-white',
    'medio': 'bg-yellow-500 text-white',
    'alto': 'bg-red-500 text-white'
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

const getRiskScoreColor = (score: number) => {
  if (score >= 50) return 'text-red-600'
  if (score >= 25) return 'text-yellow-600'
  return 'text-green-600'
}

const formatDate = (date: string) => {
  return new Date(date).toLocaleString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}

onMounted(() => {
  loadRequest()
})
</script>
