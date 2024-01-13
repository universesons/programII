<template>
  <div class="container">
    <div class="scrollable-content">
      <!-- 可滚动的内容 -->
      <h1>header部分</h1>
      <h2>题目显示部分</h2>
    <div>
      <img src="../../../assets/HIT.png" id="logo">
    </div>
    </div>
    <div class="button-container">
      <button class="button">复制</button>
      <button class="button">跳过</button>
      <button class="button">继续</button>
      <button class="button" @click="CreateNewPage('../../../../HTML/subHTML/CompilerPage.html')">新建</button>
      <button class="button" @click="gotoPage('../../../../../sidepanel.html')">返回</button>
    </div>
  </div>
</template>
<script>
export default{
  methods:{
    gotoPage(page_url){
        window.location.href = page_url;
      },
    CreateNewPage(page_url) {
      chrome.tabs.create({url: page_url});
    },
  }
}
</script>
<style>
.container {
  position: relative;
  height: 100vh; /* 设置容器高度为视窗高度 */
  padding-bottom: 100px; /* 为按钮容器留出空间 */
}

.button-container {
  position: fixed;
  bottom: 0; /* 将按钮容器固定在页面底部 */
  width: 100%; /* 撑满整个宽度 */
  display: flex;
  justify-content: space-between;
  padding: 20px;
  box-sizing: border-box; /* 让padding计算在内 */
  background-color: #f2f2f2; /* 添加背景色 */
}

.button {
  padding: 10px 20px;
  background-color: #3498db;
  color: #fff;
  border: none;
  cursor: pointer;
  /* 美化按钮样式 */
  text-align: center; /* 将文本居中 */
  text-decoration: none; /* 去除文本下划线 */
  font-size: 16px; /* 设置字体大小 */
  line-height: 1; /* 设置行高 */
  letter-spacing: 2px; /* 设置字母间距 */
  border-radius: 5px; /* 设置圆角 */
  transition: all 0.3s ease-in-out; /* 添加过渡效果 */
}

.button:hover {
  transform: scale(1.05); /* 鼠标悬停时放大按钮 */
  background-color: #2c81bf; /* 鼠标悬停时改变背景色 */
}

.scrollable-content {
  height: 100%; /* 设置滚动内容高度为容器高度 */
  overflow-y: auto;
  padding-bottom: 120px; /* 为按钮容器留出空间 */
  /* 可滚动的样式 */
}
#logo{
  position: absolute;
  top: 10px;
  right: 10px;
  width: 50px; 
}
</style>
