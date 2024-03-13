<template>
  <Codemirror
    v-model:value="code"
    :options="cmOptions"
    border
    placeholder="test placeholder"
    :height="360"
    @change="change"
    style="z-index: 1;"
  />
</template>

<script>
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

import { ref, watchEffect } from "vue"

export default {
  components: { Codemirror },
  setup(props) {
    let code = ref(`print('hello,world!')`)
    watchEffect(() => {
      if (props.PreCode) {
        code.value = props.PreCode
      }
    })
    return {
      code,
      cmOptions: {
        mode: "python", // Language mode
        theme: "base16-light", // Theme
      },
    }
  },
  props:['PreCode']
}


</script>

<style scoped>
:deep(.CodeMirror) {
  font-size: larger;
}

:deep(.CodeMirror-linenumber) {
  color: #888;
}
:deep(.CodeMirror .CodeMirror-scroll) {
  background-color: #ffffff;
}

</style>
