<template>
  <div class="container">
    <div class="header">
      <div class="return">
        <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
          <i class="bi bi-arrow-left"></i>
        </button>
      </div>
    </div>
    <div class="scrollable-content">
      <div class="stem" >
        {{ questionStem }}
        <!-- <v-md-editor :value="questionStem" mode="preview"></v-md-editor> -->
      </div>
      <div class="answer" v-if="isShowAnswer">
        {{ questionAnswer }}
      </div>
      <div class="analysis" v-if="isShowAnswer">
        {{ questionAnalysis }}
      </div>
    <div>
      <img src="../../../assets/HIT.png" id="logo">
    </div>
    </div>
    <div class="button-container">
      <button class="button" @click="showAnswer">答案</button>
      <button class="button">复制</button>
      <button class="button">跳过</button>
      <button class="button" @click="CreateNewPage('../../../../HTML/subHTML/CompilerPage.html')">新建</button>
    </div>
  </div>
</template>
<script>
import * as apis from '../../../api/api.js'

export default{
  data(){
    return{
      content:'',
      questionStem:'题干部分测试',
      questionAnswer:'答案',
      questionAnalysis:'解析',
      isShowAnswer:false,
      receivedObject:'null',

    }
  },
  methods:{
    gotoPage(page_url){
        window.location.href = page_url;
      },
    CreateNewPage(page_url) {
      chrome.tabs.create({url: page_url});
    },
    showAnswer(){
      this.isShowAnswer = !this.isShowAnswer
    },
    //根据题目id调取题目
    ReceiveQuestion(QuestionId){
      apis.getTextMessage(QuestionId).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
      })
    },
  },
  mounted() {
    chrome.storage.onChanged.addListener(this.updateContent)
    // this.ReceiveQuestion(34)// 测试用34
    // this.parseStem()
    // this.testttt()
    let param = JSON.parse(localStorage.getItem('contentId')).contentId
    this.contentId = param.id
    this.ReceiveQuestion(this.contentId)
  },
}
</script>
<style>
.container {
  position: relative;
  height: 100vh; /* 设置容器高度为视窗高度 */
  padding-bottom: 100px; /* 为按钮容器留出空间 */
}
.header{
  height: 25px;

}
.stem {
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  /* overflow-y: auto;  */
  height: auto; 
  border: 1px solid ;
}
.answer{
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  border: 1px solid ;
}
.analysis{
  padding: 20px;
  box-sizing: border-box;
  background-color: #fff;
  border: 1px solid ;
}
.return{
    margin-top: 5px;
    margin-left: 5px;
    border: 0;
    display:flex;
    justify-content:center;
    align-items:center;
    width:25px;
    height:25px;
    font-size:30px;
    color:#969ba3;
    background-color:transparent;
    cursor:pointer;
    transition:all .3s;
}
.return:hover{
    color:#000000;
    transform:scale(1.2)
}
.bi-arrow-left{
  font-size: 25px;
}
.button-container {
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
  height: 100%; 
  overflow-y: auto;
  padding-bottom: 120px; 
}
#logo{
  position: absolute;
  top: 10px;
  right: 10px;
  width: 50px; 
}
</style>
