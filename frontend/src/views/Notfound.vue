<template>
  <div class="not-found">
    <h1>404 - 页面未找到</h1>
    <p>你访问的路径不存在，请返回首页</p>
    <button @click="$router.push('/dashboard')">返回首页</button>
  </div>
</template>

<style scoped>
.not-found {
  text-align: center;
  padding: 50px;
}
button {
  padding: 8px 16px;
  margin-top: 20px;
  cursor: pointer;
}
</style>