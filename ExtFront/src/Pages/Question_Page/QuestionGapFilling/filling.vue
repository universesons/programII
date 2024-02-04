<template>
  <div class="container">
    <div class="header">
      <div class="return">
        <button class="return" @click="gotoPage('../../../../../sidepanel.html')">
          <i class="bi bi-arrow-left"></i>
        </button>
      </div>
    </div>
  <div class="centered">
    <p style="font-weight: bold;">{{ message }}</p>
    <button @click="handleClick">确定</button>
  </div>
  </div>
</template>

<script>
export default {
  data() {    
    return {
      message: '请您选择合适的区域'
    };
  },
  methods: {
    handleClick() {
      chrome.tabs.create({url: "../../HTML/newtab.html"});
    },
    gotoPage(page_url){
        window.location.href = page_url;
    },
  }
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
    background-color:#fff;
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
.centered {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
  font-size: 30px;
}
</style>
