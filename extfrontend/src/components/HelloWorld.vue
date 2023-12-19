<template>
  <div class="hello">
    <!-- show books list -->
    <ul>
      <li v-for="(answer, index) in answers" :key="index" style="display:block">
        {{index}}-{{answer.index}}-{{answer.content}}
      </li>
    </ul>
    <!-- form to add a book -->
    <form action="">
      输入序号：<input type="text" placeholder="index" v-model="inputAns.index"><br>
      输入内容：<input type="text" placeholder="content" v-model="inputAns.content"><br>
    </form>
    <button type="submit" @click="msgSubmit()">提交</button>
  </div>  
</template>

<script>
import { getAnswers, postAnswer } from '@/api/api';

export default {
  name: 'HelloWorld',
  data () {
    return {
      // books list data
      answers: [
        {index: '0', content: '陕宝才'},
      ],
      // book data in the form
      inputAns: {
        "index": "",
        "content": "",
      }
    }
  },
  methods: {
    loadMsgs () {
      getAnswers().then(res => {
        this.answers = res.data
      })
    }, // load books list when visit the page
    msgSubmit () {
      postAnswer(this.inputAns.index, this.inputAns.content).then(res => {
        console.log(res)
        this.loadMsgs()
      })
    } // add a book to backend when click the button
  },
  created: function () {
    this.loadMsgs()
  }
}
</script>

<!-- Add "scoped" attribute to limit CSS to this component only -->
<style scoped>
h3 {
  margin: 40px 0 0;
}
ul {
  list-style-type: none;
  padding: 0;
}
li {
  display: inline-block;
  margin: 0 10px;
}
a {
  color: #42b983;
}
</style>
