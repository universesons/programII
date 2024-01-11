<template>
  <div>
    <div class="btn-box">
      <!-- <button @click="goToPage('login')" class="btn">跳转到页面1</button> -->
      <button @click="gotoPage('../../../../HTML/subHTML/QuestionProgramming.html')" class="btn">programming</button>
      <button @click="gotoPage('../../../../HTML/subHTML/QuestionChoice.html')" class="btn">choice</button>
      <button @click="gotoPage('../../../../HTML/subHTML/QuestionAnswer.html')" class="btn">answer</button>
      <button @click="sendContent()" class="btn">发送信息</button>
      <!-- <button @click="goToPage('Mid')" class="btn">跳转到页面5</button> -->
    </div>
    <div>
      {{ content }}
    </div>
  </div>
</template>

<script>
import { getAnswers, postAnswer, postContent } from '../../../api/api.js'

export default {
data(){
  return{
    content: ''
  }
},
methods: {
  gotoPage(page_url){
    window.location.href = page_url;
  },
  updateContent(changes, namespace) {
    for (let key in changes) {
      if (key === 'content') {
        let storageChange = changes[key];
        this.content = storageChange.newValue;
      }
    }
  },
  // 使用getAnswers函数获取内容
  fetchAnswers() {
    getAnswers().then(response => {
      this.answers = response.data
    }).catch(error => {
      console.error(error)
    })
  },
  // 使用sendContent函数发送内容
  sendContent() {
    postContent(this.content).then(response => {
      console.log(response.data)
    }).catch(error => {
      console.error(error)
    })
  }
},
// 当存储的数据发生变化时，就会调用updateContent方法
mounted() {
  chrome.storage.onChanged.addListener(this.updateContent);
},
// 移除了这个事件监听器，以防止在组件销毁后继续触发更新
beforeDestroy() {
  chrome.storage.onChanged.removeListener(this.updateContent);
},
created(){
  this.fetchAnswers()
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