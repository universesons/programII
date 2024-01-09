<template>
    <div class="centered">
      <p style="font-weight: bold;">{{ message }}</p>
      <button @click="handleClick">确定</button>
    </div>
  </template>
  
  <script>
  export default {
    data() {    
      return {
        message: '请您选择合适的区域'
      };
    },
    methods: {
      handleClick() {
        // alert('确定按钮被点击了！');
        chrome.tabs.create({url: "../../newtab.html"});
      }
    }
  };
  </script>
  
  <style scoped>
  .centered {
    position: absolute;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    text-align: center;
    font-size: 30px;
  }
  </style>
  