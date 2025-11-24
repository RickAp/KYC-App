import axios from 'axios'
import type { VerificationRequest, VerificationRequestCreate } from '@/types'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

export const verificationApi = {
  async getRequests(params?: { name?: string; status?: string }) {
    const response = await api.get<VerificationRequest[]>('/api/verification-requests', { params })
    return response.data
  },

  async getRequest(id: number) {
    const response = await api.get<VerificationRequest>(`/api/verification-requests/${id}`)
    return response.data
  },

  async createRequest(data: VerificationRequestCreate) {
    const response = await api.post<VerificationRequest>('/api/verification-requests', data)
    return response.data
  },

  async updateStatus(id: number, status: string) {
    const response = await api.patch<VerificationRequest>(`/api/verification-requests/${id}`, { status })
    return response.data
  }
}

