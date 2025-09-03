<style scoped>
* {
  padding: 0;
  margin: 0%;
  outline: none;
  border: none;
  font-family: poppins;
}

body {
  height: 100vh;
  display: flex;
  background-position: center;
  background-repeat: no-repeat;
  background-size: cover;
  height: 100vh;
  width: 100%;
  background-image: url(back.png);
  justify-content: center;
  align-items: center;
}

#login-form {
  width: 500px;
  height: 440px;
  background-color: rgb(255, 255, 255, 0.1);
  border-radius: 14px;
  display: flex;
  flex-direction: column;
  justify-content: center;
  align-items: center;
  border: 1px solid rgba(255, 255, 255, 0.329);
  backdrop-filter: blur(10px);
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.1);
}

h1 {
  /*  */
  font-size: 2.5rem;
  margin: 25px;
}

.input-wrap {
  border: 1px solid white;
  display: flex;
  margin-bottom: 25px;
  height: 50px;
  width: 80%;
  border-radius: 8px;
  justify-content: center;
}

input {
  background-color: transparent;
  font-size: 1.2rem;
  /*  */
  padding: 10px 20px;
}

input::placeholder {
  /*  */
  font-size: 1.2rem;
}

.remember-me {
  display: flex;
  justify-content: space-between;
  align-items: centers;
  width: 80%;
  /*  */
  position: relative;
  top: -20px;
}

.remember-me > a {
  /*  */
  text-decoration: none;
  position: relative;

  left: 150px;
}

.remember-me > a:hover {
  text-decoration: underline;
}

.button {
  width: 30%;
  height: 50px;
  /* background- */
  color: black;
  font-size: 1.2rem;
  border-radius: 8px;
  cursor: pointer;
}

.button:hover {
  background-color: rgb(108, 167, 255);
  /*  */
}

.reg {
  margin-top: 20px;
  position: relative;
  top: -20px;
}

.reg > a {
  text-decoration: none;
  position: relative;
}

.reg > a:hover {
  text-decoration: underline;
}

.fa-solid {
  font-size: 1.2rem;
  margin: 10px;
}

.input-wrap i {
  font-size: 1.2rem;
  margin: 10px;
}

.input-wrap input:focus {
  outline: none;
}
</style>

<template>
  <section id="login-form">
    <h1>WELCOME</h1>
    <!-- <form action="http://localhost:80/sign_in" method="post"> -->
    <div class="input-wrap">
      <input type="text" placeholder="Your email" spellcheck="false" required v-model="email" />
      <i class="fa-solid fa-envelope"></i>
    </div>

    <div class="input-wrap">
      <input
        type="password"
        placeholder="Password"
        spellcheck="false"
        required
        v-model="password"
      />
      <i class="fa-solid fa-lock"></i>
    </div>
    <div class="remember-me">
      <p>
        <input type="checkbox" />
        Remember me
        <a href="forgot_passdword.html">Forgot password</a>
      </p>
    </div>
    <button class="button" type="submit" @click="handleSubmit" value="Login">Login</button>

    <p class="reg">Don't have an account? <a href="register.html">Register</a></p>
    <!-- </form> -->
  </section>
</template>

<script lang="ts" setup>
import { ref } from 'vue'
import axios from 'axios'
const email = ref('')
const password = ref('')
const handleSubmit = () => {
  console.log('username:', email.value)
  console.log('password:', password.value)
  // fetch('http://localhost:80/sign_in', {
  //   method: 'POST',
  //   body: JSON.stringify({ email: email.value, password: password.value }),
  // })
  //   .then((res) => {
  //     // if (res != 200) {
  //     console.log(res.json())
  //     // alert('密码或账号错误, 请重试')
  //     // } else {
  //     // alert('登录成功')
  //     // window.location.href = '/'
  //     // }
  //   })
  //   .catch((err) => {
  //     console.log(err)
  //   })
  if (email.value === '123456@qq.com' && password.value === '123456') {
    alert('登录成功')
    window.location.href = '/'
  } else {
    alert('密码或账号错误, 请重试')
  }
}
</script>
