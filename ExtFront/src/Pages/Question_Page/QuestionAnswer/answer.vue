<template>
  <div id="app">
    <div class="header">
      <div class="return">
        <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
          <i class="bi bi-arrow-left"></i>
        </button>
      </div>
    </div>
    <div id="main-content">
      <div class="stem" >
        题目：{{ questionStem }}
      </div>
      <div class="answer" v-if="isShowAnswer">
        {{ questionAnswer }}
      </div>
      <div class="analysis" v-if="isShowAnswer">
        {{ questionAnalysis }}
      </div>
    </div>
    <div id="reply-area">
      <div id="reply-header">
        <h2>&nbsp;回答</h2>
        <div>
          <button class="reply-button" @click="showAnswer">不会</button>
          <button class="reply-button">跳过</button>
          <button class="reply-button">提交</button>
        </div>
      </div>
      <div id="reply-body">
        <textarea v-model="reply" placeholder="请输入你的回答..."></textarea>
      </div>
    </div>
  </div>
</template>

<script>
import * as apis from '../../../api/api.js'
export default {
  data() {
    return {
      content:'',
      reply: '', 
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
    showAnswer(){
      this.isShowAnswer = !this.isShowAnswer
    },
    ReceiveQuestion(QuestionId){
      apis.getTextMessage(QuestionId).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
      })
    },
    parseStem(){
      const stemRegex = /^(.*?)选项:/s;
      const optionsRegex = /选项:(.*)$/s;
      const stemMatch = this.questionStem.match(stemRegex)
      const optionsMatch = this.questionStem.match(optionsRegex)
      this.questionDescription = stemMatch
      if(stemMatch && optionsMatch) {
        this.questionDescription = stemMatch[1].trim()
        const optionsArray = optionsMatch[1].trim().split(/(?=A:|B:|C:|D:)/)
        this.options = optionsArray.reduce((acc, option) => {
          const [key, value] = option.split(/:(.+)/)
          acc[`option${key}`] = value.trim()
          return acc
        }, {})

        this.optionA = this.options.optionA
        this.optionB = this.options.optionB
        this.optionC = this.options.optionC
        this.optionD = this.options.optionD
      } else {
        console.error('Matching failed')
      }
    }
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
  updated(){

  },
}
</script>

<style>
#app {
  display: flex;
  flex-direction: column;
  height: 100vh;
}
#main-content {
  flex: 1;
  overflow-y: auto;
}
#reply-area {
  position: fixed;
  bottom: 5px;
  left: 0;
  width: 100%;
  height: 30%;
  background-color: #f2f2f2;
}
#reply-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 5px;
  border-bottom: 1px solid #ccc;
}

#reply-body {
  padding: 10px;
  height: calc(100% - 50px);
  display: flex;
  flex-direction: column;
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
textarea {
  width: 100%;
  height: 90%;
  bottom: 10px;
  /* flex:1; */
  padding: 10px;
  font-size: 16px;
  border: none;
  border-radius: 5px;
  resize: none;
  box-sizing: border-box;
}
</style>
  