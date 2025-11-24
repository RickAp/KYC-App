export interface VerificationRequest {
  id: number
  full_name: string
  email: string
  phone: string
  country: string
  document_type: string
  document_number: string
  document_url?: string
  selfie_url?: string
  status: string
  risk_score: number
  risk_level: string
  created_at: string
  updated_at: string
}

export interface VerificationRequestCreate {
  full_name: string
  email: string
  phone: string
  country: string
  document_type: string
  document_number: string
  document_url?: string
  selfie_url?: string
}

