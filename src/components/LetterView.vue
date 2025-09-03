<template>
  <div class="letter-view">
    <div class="cover" v-if="show">
      <div class="wrapper">
        <textarea v-model="letter" @keydown.tab.stop="handleTab" placeholder="输入内容"></textarea>
      </div>
      <!-- <div class="letter-cover bottom-part"></div> -->
      <div class="letter-cover top">
        <div class="letter-cover-inner"></div>
      </div>
      <div class="letter-cover bottom"></div>
    </div>
    <div class="button-wrapper">
      <el-button type="primary" @click="MoveCover" v-if="show">发送</el-button>
    </div>
    <el-result
      icon="success"
      title="发送成功"
      sub-title="您的信件已发送, 点击下方返回主页"
      v-if="!show"
    >
      <template #extra>
        <el-button type="primary" @click="router.push({ name: 'home' })">返回主页</el-button>
      </template>
    </el-result>
  </div>
</template>

<script setup lang="ts">
const show = ref(true)
import { ref } from 'vue'
import { watch } from 'vue'
const letter = ref('亲爱的菲奥娜:\n\t我不回南方了, 我在这里找到了比啤酒更好喝的东西.')
import { useRouter } from 'vue-router'
const router = useRouter()
watch(letter, (newValue) => {
  letter.value = newValue.replace(/\t/g, '   ')
})

const handleTab = (event: KeyboardEvent) => {
  // 防止默认的Tab行为（切换焦点）
  event.preventDefault()

  // 获取当前textarea元素
  const textarea = event.target as HTMLTextAreaElement

  // 获取当前光标位置
  const start = textarea.selectionStart
  const end = textarea.selectionEnd

  // 插入制表符
  letter.value = letter.value.substring(0, start) + '\t' + letter.value.substring(end)

  // 移动光标到制表符后面
  const newPosition = start + 1
  textarea.setSelectionRange(newPosition, newPosition)
}

function MoveCover() {
  // $(".letter-cover").
  document.getElementsByClassName('letter-cover')[0].style = 'transform: translateY(0em);'
  document.getElementsByClassName('letter-cover')[1].style = 'transform: translateY(0em);'
  setTimeout(() => {
    show.value = false
  }, 1000)
}
</script>

<style scoped>
.letter-view {
  width: 50vw;
  display: flex;
  gap: 4em;
  justify-content: center;
}

.wrapper {
  background-color: #ffffff;
  padding: 3em;
  border-radius: 0.5em;
  /* background-color: red; */
}

.cover {
  & .letter-cover {
    transition: all 0.5s ease-in-out;
  }

  & .letter-cover {
    transform: translateY(50em);
  }

  &:hover textarea {
    /* min-height: calc(var(--line-height) * 9); */
    max-height: 90vh;
  }
}

.button-wrapper {
  display: flex;
  gap: 1em;
  flex-direction: column;
  justify-items: center;
  justify-content: center;
}

textarea {
  width: 35em;
  --font-size: 1.5em;
  --gap-times: 0.2;
  --line-height: calc(var(--font-size) * (1 + var(--gap-times)));
  font-size: var(--font-size);
  line-height: var(--line-height);
  padding-top: calc(var(--font-size) * var(--gap-times));
  background-image: linear-gradient(180deg, #c2c2c2 1px, transparent 0);
  background-size: 100% var(--line-height);
  resize: none;
  color: black;
  min-height: calc(var(--line-height) * 9);
  border: none;
  border-radius: 0.5em;
  font-family: 'MaoKenZhuYuan';
  &:focus,
  &:active {
    outline: none;
  }
}

.letter-cover {
  top: 14em;
  position: absolute;
  background-color: #f6f0c2;
  width: 60em;
  height: 30em;
  left: calc(50% - 34em);
}

.top {
  clip-path: polygon(0% 0%, 30% 40%, 70% 40%, 100% 0%, 100% 100%, 0% 100%);
  outline: 20px solid black;
}
.bottom {
  top: 10em;
  z-index: -1;
}

.letter-cover-inner {
  /* background-color: red; */
  height: 200px;
  width: 200px;
}
</style>
