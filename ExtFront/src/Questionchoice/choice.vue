<template>
  <div class="container">
    <div class="scrollable-content">
      <!-- 题干部分 -->
      <div class="question">
        <!-- 题干内容 -->
        <h1>这是可滚动的主要内容</h1>
        <h2>这是可滚动的主要内容</h2>
      </div>
      <!-- 选择题选项部分 -->
      <div class="options">
        <div class="option">
          <input type="radio" id="optionA" name="option" value="A">
          <label for="optionA">A. 选项A的内容</label>
        </div>
        <div class="option">
          <input type="radio" id="optionB" name="option" value="B">
          <label for="optionB">B. 选项B的内容</label>
        </div>
        <div class="option">
          <input type="radio" id="optionC" name="option" value="C">
          <label for="optionC">C. 选项C的内容</label>
        </div>
        <div class="option">
          <input type="radio" id="optionD" name="option" value="D">
          <label for="optionD">D. 选项D的内容</label>
        </div>
        <div id="num">1/10</div>
      </div>
     
    </div>
    <div class="button-container">
      <button class="button" @click="showNotUnderstand">不会</button>
      <button class="button" @click="skipQuestion">跳过</button>
    </div>
  </div>
</template>

<script>
export default {
  methods: {
    showNotUnderstand() {
      // 处理点击不会按钮的逻辑
    },
    skipQuestion() {
      // 处理点击跳过按钮的逻辑
    }
  }
}
</script>

<style>
.container {
  position: relative;
  height: 100vh;
  padding-bottom: 100px; /* 为按钮容器留出空间 */
}

.question {
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  overflow-y: auto; /* 允许题干内容区域滚动 */
  height: 60vh; /* 设置题干内容区域的高度 */
}

.button-container {
  left: 0;
  position: fixed;
  bottom: 0;
  width: 100%;
  display: flex;
  justify-content: space-between;
  padding: 20px;
  box-sizing: border-box;
  background-color: #f2f2f2;
}

.button {
  padding: 10px 20px;
  background-color: #3498db;
  color: #fff;
  border: none;
  cursor: pointer;
  text-align: center;
  text-decoration: none;
  font-size: 16px;
  line-height: 1;
  letter-spacing: 2px;
  border-radius: 5px;
  transition: all 0.3s ease-in-out;
}

.button:hover {
  transform: scale(1.05);
  background-color: #2c81bf;
}

.scrollable-content {
  height: calc(100% - 100px);
  overflow-y: auto;
  padding-bottom: 120px; /* 为按钮容器留出空间 */
}

.options {
  position: fixed;
  bottom: 55px;
  left: 0;
  right: 0;
  padding: 20px;
  box-sizing: border-box;
  background-color: #f2f2f2;
  z-index: 1; /* 确保选项部分在最上层 */
}

#num{
  font-size: larger;
  text-align: center;
}

.option:hover {
  transform: scale(1.05);
  color:#2c81bf;
}

.option {
  margin-bottom: 10px;
  
}

input[type="radio"] {
  display: none;
  
}

label {
  display: block;
  padding: 10px;
  border: 1px dashed;
  border-color: rgb(1, 30, 62);
  border-radius: 5px;
  cursor: pointer;
  box-shadow: 0 0 10px rgba(0,0,0,0.2);
}

input[type="radio"]:checked + label {
  background-color: #3498db;
  color: #fff;
}
</style>
