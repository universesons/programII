<script>
  import * as apis from '../../api/api.js'
  import Button1 from "../../components/button1.vue";
  import codeLog from "../../components/codeLog.vue";
  import codeEditor from "../../components/codeEditor.vue";
  import menu from "../../components/codemenu.vue";
  export default {
    data(){
      return{
        qId:-1,
        receivedObject:{},
        questionStem:'',
        questionAnswer:'',
        questionAnalysis:'',
      }
    },
    components:{
      'button-1':Button1,
      'code-log':codeLog,
      'code-editor':codeEditor,
      'codemenu':menu
    },
    methods:{
      ReceiveQuestion(QuestionId){
        apis.getTextMessage(QuestionId).then(data=>{
          this.receivedObject = data
          this.questionStem = this.receivedObject.stem
          this.questionAnswer = this.receivedObject.answer
          this.questionAnalysis = this.receivedObject.analysis
        })
    },
    },
    mounted(){
      let param = JSON.parse(localStorage.getItem('contentId')).contentId
      this.qId = param['id']
      if(this.qId != -1){
        this.ReceiveQuestion(this.qId)
      }
    }
  }
</script>
<template>
    <div class="container">
      <div class="problem-section">
        <h1 class="problem-title">问题标题</h1>
        <div class="problem-description">
          <div>问题描述</div>
          <div>{{ questionStem }}</div>
          <div>示例</div>
        </div>
        <div class="problem-footer">
        </div>
      </div>
      <div class="editor-section">
        <div class="language-tabs">
          <codemenu />
          <!-- More tabs... -->
        </div>
        <!-- <textarea class="code-editor">
          // 代码编辑器
        </textarea> -->
        <div class="editor-footer">
          <button-1 iconClass="bi bi-caret-right-fill" buttontext="运行"/>         
          <button-1 iconClass="bi bi-box-arrow-in-up" buttontext="提交"/>

        </div>
        <code-editor></code-editor>
        <div class="log">
          <code-log></code-log>
        </div>
        <!-- <div class="editor-footer">
          <button-1 iconClass="bi bi-caret-right-fill" buttontext="运行"/>         
          <button-1 iconClass="bi bi-box-arrow-in-up" buttontext="提交"/>

        </div> -->
      </div>
    </div>
  </template>
  
  <style scoped>
body, html {
  height: 100%;
  margin: 0;
  font-family: Arial, sans-serif;
  background-color: #f5f5f5;
}

.container {
  display: flex;
  justify-content: space-between;
  padding: 20px;
  height: calc(100vh - 40px);
}

.problem-section {
  width: 46%;
  background-color: #fff;
  padding: 20px;
  border-radius: 10px;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
}

.editor-section{
  width: 46%;
  background-color: #fdfdfd;
  padding: 20px;
  border-radius: 10px;
  box-shadow: 0 0 10px rgba(0,0,0,0.1);
}
.problem-title, .language-tabs {
  font-size: 1.5rem;
  color: #333;
  margin-bottom: 20px;
  text-align: center;
}

.problem-description {
  margin-bottom: 20px;
  line-height: 1.5;
}

.problem-footer, .editor-footer {
  display: flex;
  justify-content: space-around;
  margin-top: 10px;
  background-color: rgb(250, 250,250);
}

.language-tabs {
  display: flex;
  justify-content: space-around;
  margin-bottom: 10px;
}

.code-editor {
  width: 100%;
  height: 300px;
  margin-bottom: 20px;
  border: 1px solid #ccc;
  border-radius: 5px;
  padding: 10px;
  font-family: 'Courier New', monospace;
}
  .editor-footer {
    display: flex;
    justify-content: space-between;
  }
  .log{
    display: flex;

  }
  </style>
  