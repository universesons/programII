<script>
export default {
  data() {
    return {
      scrollPosition: 0, // 用于存储滚动条的位置
      test:0
    }
  },
  methods: {
    gotoPage(page_url){
      window.location.href = page_url
    },
    updateScrollPosition(position) {
      this.scrollPosition = position
    },
    openOverplay(){
      // 发送一个消息来激活主页面的遮罩页面
      chrome.runtime.sendMessage({action:"openOverlay"})
      this.test = 100
    }
  },
  mounted() {
    let vm = this
    chrome.runtime.onMessage.addListener(function(request, sender, sendResponse) {
      if (request.scrollPosition) {
        vm.updateScrollPosition(request.scrollPosition)
      }
    })
  },
}
</script>





<template>

  <div class="header">
  </div>
  <div class="body">
    <button @click="gotoPage('../../../../../sidepanel.html')">返回</button>
    <button @click="openOverplay">遮罩页面</button>
    <div>
      scrollbar的位置是：{{ scrollPosition }}
    </div>
    <div>
      {{ test }}
    </div>
  </div>
  <div class="footer">
  </div>

</template>
