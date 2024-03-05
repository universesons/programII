<template>
  <Codemirror
    v-model:value="code"
    :options="cmOptions"
    border
    placeholder="test placeholder"
    :height="400"
    @change="change"
  />
</template>

<script>
import Codemirror from "codemirror-editor-vue3";

// placeholder
import "codemirror/addon/display/placeholder.js";

// language
import "codemirror/mode/python/python.js"; // Import Python mode
// placeholder
import "codemirror/addon/display/placeholder.js";
// theme
import "codemirror/theme/dracula.css";

import { ref } from "vue";
export default {
  components: { Codemirror },
  setup() {
    const code = ref(`
# 请在如下部分完成你的python代码
for i in range(9):
  print(i)
  
`);

    return {
      code,
      cmOptions: {
        mode: "python", // Change mode to Python
        theme: "dracula", // Theme
      },
    };
  },
};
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
