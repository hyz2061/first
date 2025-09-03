<template>
  <div>
    <el-form>
      <h1>登录</h1>
      <hr />
      用户名
      <el-input>
        <template #prefix>
          <i class="el-icon-user"></i>
        </template>
      </el-input>
      密码
      <el-input>
        <template #prefix>
          <i class="el-icon-lock"></i>
        </template>
      </el-input>
      <el-button type="primary">登录</el-button>
      <el-button type="primary">注册</el-button>
    </el-form>
  </div>
</template>

<script setup lang="ts"></script>

<style scoped></style>
