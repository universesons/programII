<template>
    <div>
      <div class="btn-box">
        <button @click="goToPage('login')" class="btn">跳转到页面1</button>
        <button @click="goToPage('programming')" class="btn">跳转到页面2</button>
        <button @click="goToPage('choice')" class="btn">跳转到页面3</button>
        <button @click="goToPage('answer')" class="btn">跳转到页面4</button>
        <button @click="goToPage('Mid')" class="btn">跳转到页面5</button>
      </div>
        <router-view></router-view>
          <!-- <button @click="goToPage('login')">跳转到页面1</button>
          <button @click="goToPage('programming')">跳转到页面2</button>
          <button @click="goToPage('choice')">跳转到页面3</button>
          <button @click="goToPage('answer')">跳转到页面4</button> -->
      
    </div>
  </template>
  
  <script>
  export default {
    methods: {
      goToPage(page) {
        this.$router.push('/' + page);
      }
    }
  }
  </script>
<style scoped>
.btn{
  position: relative;
  background: #0ee0ef;
  background: radial-gradient(hsl(140, 1%, 40%), hsl(0, 0%, 69%));
  font-size: 0.8rem;
  text-shadow: 0 -1px 0 #c3af07;
  color: white;
  border: 1px solid hsl(54, 100%, 20%);
  border-radius: 1em;
  height: 60px;
  width: 60px;
  z-index: 4;
  outline: none;

  box-shadow: inset 0 1px 0 hsl(120, 1%, 14%),
              0 2px 0 hsl(54, 100%, 20%),
              0 3px 0 hsl(54, 100%, 18%),
              0 4px 0 hsl(54, 100%, 16%),
              0 5px 0 hsl(54, 100%, 14%),
              0 6px 0 hsl(54, 100%, 12%),
              0 7px 0 hsl(54, 100%, 10%),
              0 8px 0 hsl(54, 100%, 8%),
              0 9px 0 hsl(54, 100%, 6%);
}
.btn:active{
  top: 2px;
  box-shadow: inset 0 1px 0 hsl(54, 100%, 50%),
              0 2px 0 hsl(54, 100%, 16%),
              0 3px 0 hsl(54, 100%, 14%),
              0 4px 0 hsl(54, 100%, 12%),
              0 5px 0 hsl(54, 100%, 10%),
              0 6px 0 hsl(54, 100%, 8%),
              0 7px 0 hsl(54, 100%, 6%);
}
.btn-box {  
    display: flex;  
    justify-content: space-between;  
  }
</style>