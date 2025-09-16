<script>
import * as apis from '../../api/api.js'
import Button1 from "../../components/button1.vue"
import codeLog from "../../components/codeLog.vue"
// import codeEditor from "../../components/codeEditor.vue"
import menu from "../../components/codemenu.vue"


import Codemirror from "codemirror-editor-vue3"

// placeholder
import "codemirror/addon/display/placeholder.js"

// language
import "codemirror/mode/clike/clike.js"
import "codemirror/mode/python/python.js"
// placeholder
import "codemirror/addon/display/placeholder.js"
// theme
import "codemirror/theme/base16-light.css"

export default {
  data() {
    return {
      qId: -1,
      receivedObject: {},
      questionStem: '',
      parsedQuestionStem:'',
      questionAnswer: '',
      questionAnalysis: '',
      questionCode: 'print("hello,world!")',
      qCodeState: '',
      qCodeLog: 'log',
      qCodeLogAnalysis: 'analysis',
    }
  },
  components: {
    'button-1': Button1,
    'code-log': codeLog,
    // 'code-editor':codeEditor,
    'codemenu': menu,
    'Codemirror': Codemirror,
  },
  methods: {
    ReceiveQuestion(QuestionId) {
      apis.getTextMessage(QuestionId).then(data => {
        this.receivedObject = data
        this.questionStem = this.receivedObject.stem
        this.questionAnswer = this.receivedObject.answer
        this.questionAnalysis = this.receivedObject.analysis
        this.parseCode(this.questionStem)
      })
    },
    parseCode(str) {
      const regex = /```python([\s\S]*?)```/g
      // const Qregex = /^.*?```/s
      const match = regex.exec(str)
      if (match) {
        this.questionCode = match[1]
        this.parsedQuestionStem = this.questionStem.replace(this.questionCode,"")
        this.parsedQuestionStem = this.parsedQuestionStem.replace("```python```","")
      }
      else {
        console.log('解析失败')
      }
    },
    postCode() {
      apis.postPyCode(this.questionCode).then(data => {
        this.qCodeState = data["state"]
        this.qCodeLog = data["output"]
      }).catch()
    }
  },
  mounted() {
    let param = JSON.parse(localStorage.getItem('contentId')).contentId
    this.qId = param['id']
    if (this.qId != -1) {
      this.ReceiveQuestion(this.qId)
    }
    // this.parseCode(this.questionStem)
  },

  // components: { Codemirror },
  setup() {
    // let code = ref(`print('hello,world!')`);
    return {
      // code,
      cmOptions: {
        mode: "python", // Language mode
        theme: "base16-light", // Theme
      },
    }
  },
}
</script>
<template>
  <div class="container">
    <div class="problem-section">
      <h1 class="problem-title">题目</h1>
      <div class="problem-description">
        <!-- <div>问题描述</div> -->
        <div>{{ parsedQuestionStem }}</div>
        <div></div>
      </div>
      <div class="problem-footer">
      </div>
    </div>
    <div class="editor-section">
      <h1 class="editor-title">代码编辑</h1>
      <div class="editor-footer">
        <codemenu />
        <div class="btn-container">
          <button-1 class="btn" iconClass="bi bi-caret-right-fill" buttontext="运行" @click="postCode()" />
          <button-1 class="btn" iconClass="bi bi-box-arrow-in-up" buttontext="提交" />
          <button-1 class="btn" iconClass="bi bi-arrow-repeat" buttontext="刷新" />
        </div>
      </div>
      <div class="code-editor-box">
        <!-- 由于不会写跨组件的双向数据绑定，因此决定把code-editor展开 -->
        <!-- <code-editor :PreCode="questionCode"></code-editor> -->
        <Codemirror v-model:value="questionCode" :options="cmOptions" border placeholder="test placeholder"
          :height="'100%'" @change="change" style="z-index: 1;" />
      </div>
      <div class="log-box">
        <code-log :codeLog="qCodeLog"></code-log>
      </div>
    </div>
  </div>
</template>

<style scoped>
.container {
  display: flex;
  justify-content: space-between;
  padding: 20px;
  height: calc(100vh - 40px);
  /* background-color: #333; */
}

.problem-section {
  box-sizing: border-box;
  width: 46%;
  background-color: #fff;
  padding: 20px;
  border-radius: 10px;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
  height: 100%;
}

/* .btn{
  display: flex;
  justify-content: flex-end;
} */
.editor-section {
  box-sizing: border-box;
  width: 50%;
  border-radius: 10px;
  box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
  height: 100%;
  padding: 20px;
}

.problem-title,
.language-tabs,
.editor-title {
  font-size: 1.5rem;
  color: #333;
  margin-bottom: 20px;
  text-align: center;
}

.problem-description {
  margin-bottom: 20px;
  line-height: 1.5;
  font-family: 'simsun';
  font-size: 15px;
}

.problem-footer {
  display: flex;
  justify-content: space-around;
  margin-top: 10px;
  background-color: rgb(250, 250, 250);
}


.language-tabs {
  display: flex;
  justify-content: space-around;
  margin-bottom: 10px;
}

@media screen and (max-width: 768px) {
  .container {
    flex-direction: column;
    align-items: center;
  }


  .problem-section,
  .editor-section {
    width: 100%;
    margin-bottom: 20px;
  }

  .log-box {
    display: none;
  }
}

.editor-footer {
  display: flex;
  justify-content: space-between;
  background-color: rgb(250, 250, 250);
}

.code-editor-box {
  height: 40%;
}


.editor-footer>codemenu {
  margin-right: auto;
}

:deep(.CodeMirror) {
  font-size: larger;
}

:deep(.CodeMirror-linenumber) {
  color: #888;
}

:deep(.CodeMirror .CodeMirror-scroll) {
  background-color: #ffffff;
}

.log-box {
  height: 42%;
}

@media screen and (max-width: 880px) {
  .log-box {
    height: 35%;
  }
}

::v-deep .panel {
  height: 100%;
}
</style>