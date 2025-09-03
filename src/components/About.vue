<template>
  <div class="container">
    <div class="block">
      <a href="jump.html">今天吃什么?</a>
    </div>
    <div class="block">
      <a href=""></a>
    </div>
    <div class="block">
      <a href=""></a>
    </div>
  </div>
</template>

<script setup lang="ts"></script>

<style scoped>
.container {
  display: flex;
  flex-wrap: wrap;
  justify-items: center;
  justify-content: center;
}

.block {
  width: 10em;
  height: 6em;
  border-radius: 2em;
  background-color: #e1f0ff22;
  flex-basis: 10em;
  gap: 2em;
  margin: 1em;
  &:hover {
    background-color: #e1f0ff44;
    box-shadow: 0.5em 0.5em 0.5em 0em #00000044;
  }
}
</style>
