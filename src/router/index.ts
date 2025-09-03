import { createRouter, createWebHistory } from 'vue-router'
import MusicView from '@/components/MusicView.vue'
import LetterView from '@/components/LetterView.vue'
import MimicFrame from '@/components/MimicFrame.vue'
import Login from '@/components/Login.vue'
import Map from '@/components/Map.vue'
import Landscape from '@/components/Landscape.vue'
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/mimic',
      name: 'mimic',
      component: MimicFrame,
      children: [
        {
          path: 'music',
          name: 'music',
          component: MusicView,
        },
        {
          path: 'map',
          name: 'map',
          component: Map,
        },
      ],
    },

    {
      path: '/',
      name: 'home',
      // component: MimicFrame,
      redirect: '/mimic/music',
    },
    {
      path: '/letter',
      name: 'letter',
      component: LetterView,
    },
    {
      path: '/login',
      name: 'login',
      component: Login,
    },
    {
      path: '/cure',
      name: 'cure',
      component: Landscape,
    },
  ],
})

export default router
