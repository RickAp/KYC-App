import { createRouter, createWebHistory } from 'vue-router'
import RequestList from '@/views/RequestList.vue'
import RequestCreate from '@/views/RequestCreate.vue'
import RequestDetail from '@/views/RequestDetail.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'list',
      component: RequestList
    },
    {
      path: '/create',
      name: 'create',
      component: RequestCreate
    },
    {
      path: '/request/:id',
      name: 'detail',
      component: RequestDetail
    }
  ]
})

export default router

