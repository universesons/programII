<template>
  <div class="container">
    <div class="header">
      <div class="return">
        <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
          <i class="bi bi-arrow-left"></i>
        </button>
      </div>
    </div>
    {{ questionStem }}
    <!-- {{ items }} -->
    <div class="stem" >
      <component v-for="(item, index) in items" :key="index" :is="item.component" :value="item.value" @input="updateValue(index, $event.target.value)" />
    </div>
    <div class="answer" v-if="isShowAnswer">
      {{ questionAnswer }}
    </div>
    <div class="analysis" v-if="isShowAnswer">
      {{ questionAnalysis }}
    </div>
    <div class="button-container">
      <button class="button" @click="showAnswer">答案</button>
      <button class="button">复制</button>
      <button class="button">跳过</button>
      <button class="button" @click="testttt">测试</button>
    </div>
  </div>
</template>

<script>
import * as apis from '../../../api/api.js'
export default {
  data() {    
    return {
      content:'',
      questionStem:'题干部分测试',
      questionAnswer:'答案',
      questionAnalysis:'解析',
      isShowAnswer:false,
      receivedObject:'null',
      items:[],
    };
  },
  methods: {
    showAnswer(){
      this.isShowAnswer = !this.isShowAnswer
    },
    gotoPage(page_url){
        window.location.href = page_url;
    },
    createItems() {
      this.items = this.questionStem.split(' ').map(word => {
        if (word === '_') {
          return { component: 'input', value: '' }
        } else {
          return { component: 'span', value: word + ' ' }
        }
      })
    },
    ReceiveQuestion(QuestionId){
      apis.getTextMessage(QuestionId).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
        this.createItems()
      })
    },

    parseStem(){
      this.questionStem =this.questionStem.replace('_','<div>')
    },
    updateValue(index, value) {
      this.items[index].value = value
    },
    testttt(){
      apis.qTest(8).then(data=>{
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
        console.log(111)
      })
    }
  },
  created(){

  },
  mounted() {
    chrome.storage.onChanged.addListener(this.updateContent)
    let param = JSON.parse(localStorage.getItem('contentId')).contentId
    this.contentId = param.id
    this.ReceiveQuestion(this.contentId)
  },
};
</script>

<style scoped>
.header{
  height: 25px;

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
.centered {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
  font-size: 30px;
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
</style>
