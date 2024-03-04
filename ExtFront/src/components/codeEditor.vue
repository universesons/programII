<template>
  <Codemirror
    v-model:value="code"
    :options="cmOptions"
    border
    placeholder="test placeholder"
    :height="350"
    @change="change"
    style="z-index: 1;"
  />
</template>

<script>
import Codemirror from "codemirror-editor-vue3";

// placeholder
import "codemirror/addon/display/placeholder.js";

// language
import "codemirror/mode/clike/clike.js";
// placeholder
import "codemirror/addon/display/placeholder.js";
// theme
import "codemirror/theme/base16-light.css";

import { ref } from "vue";
export default {
  components: { Codemirror },
  setup() {
    const code = ref(`
    // hello_world.cpp  
#include <iostream> // 包含输入输出流头文件  
  
int main() { // 定义主函数  
    std::cout << "Hello, World!" << std::endl; // 输出 "Hello, World!" 到控制台  
    return 0; // 返回 0 表示程序正常结束  
}`);

    return {
      code,
      cmOptions: {
        mode: "text/x-c++src", // Language mode
        theme: "base16-light", // Theme
      },
    };
  },
};
</script>