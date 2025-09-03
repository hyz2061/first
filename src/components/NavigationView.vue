<template>
  <div class="navigation-container">
    <div class="navigation">
      <div class="navigation-item">
        <router-link to="/" class="link">Home</router-link>
      </div>
      <div class="navigation-item">
        <router-link to="/letter" class="link">Letter</router-link>
      </div>

      <div class="navigation-item">
        <!-- <router-link to="/mimic/about" class="link">About</router-link> -->
        <a href="/CardNav.html" class="link">About</a>
      </div>
    </div>
    <div class="bar"></div>
  </div>
</template>

<script setup lang="ts"></script>

<style scoped>
.navigation-container {
  top: -3em;
  justify-self: center;
  position: absolute;
  height: 4em;
  align-content: center;
  padding: 0.3em 0.5em;
  transition: all 0.5s ease-in-out;
}

.navigation-container:hover {
  top: 0;
  & .navigation {
    top: 0;
  }

  & .bar {
    display: none;
  }
}

.navigation {
  transition: all 0.5s ease-in-out;
  display: flex;
  background-color: white;
  padding: 0 2em;
  border-radius: 2em;
  justify-content: space-around;
  align-items: center;
  height: 100%;
  position: relative;
  top: -2em;
  gap: 2em;
}

.navigation-item {
  font-weight: bold;
  font-size: 1.5em;
  & .link {
    border-radius: 0.5em;
    font-family: 'MaoKenZhuYuan';
    &:hover {
      background-color: transparent;
    }
  }
}

.bar {
  height: 0.2em;
  width: 8em;
  background-color: white;
  left: calc(50% - 4em);
  transition: all 0.5s ease-in-out;
  position: relative;
}
</style>
