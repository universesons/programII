<template>
    <div>
      <button @click="toggleDropdown" @mouseleave="handleMouseLeave" @mouseover="handleMouseOver" :style="btnStyle" class="dropdown-button"><i class="bi bi-caret-down-fill"></i>&nbsp;{{ buttonText }}</button>
      <transition name="fade">
        <ul v-if="isOpen" class="dropdown-menu">
            <li  @click="selectItem">{{ dropdownText }}</li>
        </ul>
    </transition>
    </div>
  </template>
  
  <script setup>
  import { ref } from 'vue';
  
  const isOpen = ref(false);
  const buttonText = ref('Python');
  // const items = ref([
  //   { id: 1, text: 'python' },
  //   { id: 2, text: 'C++'}
  // ]);
  const dropdownText = ref('python');
  const btnStyle = ref({
    backgroundColor: 'rgh(250,250,250)'
  });
  
  const handleMouseOver=()=>{
        btnStyle.value.backgroundColor='rgb(220,220,220)';
    };
  const handleMouseLeave=()=>{
        btnStyle.value.backgroundColor='rgb(250,250,250)';
    };

  const toggleDropdown = () => {
    isOpen.value = !isOpen.value;
  };
  
  const selectItem = () => {
    if (buttonText.value === 'python') {
    buttonText.value = 'C++';
    dropdownText.value = 'python';
  } else {
    buttonText.value = 'python';
    dropdownText.value = 'C++';
  }
    btnStyle.value.backgroundColor = 'rgb(250,250,250)';
    isOpen.value = false;
  };
  </script>
  
  <style scoped>
.dropdown-button {  
  /* padding: 10px 20px;   */
  width: 90px;
  height: 42px;
  font-size: 16px;  
  border: none;  
  cursor: pointer;  
  border-radius: 10%;  
  font-weight: 600;
  transition: background-color 0.3s ease; /* 平滑的背景色过渡 */  
}   
.dropdown-menu{
  position: absolute;
  list-style: none;
  margin: 0;
  padding: 0;
  overflow: hidden;
  max-height: 400;
  z-index: 2;
  transition: max-height 0.5s ease;
}
.fade-enter-active, .fade-leave-active {
  transition: opacity 0.5s;
}
.fade-enter, .fade-leave-to {
  opacity: 0;
}

.dropdown-menu li {  
  cursor: pointer;  
  display: flex;
  align-items: center;
  justify-content: center;
  /* padding: 0px 0px; */
  width: 90px;
  height: 40px;
  font-size: 16px;  
  border: none;  
  cursor: pointer;  
  border-radius: 5%;  
  background-color: rgb(250,250,250);  
  transition: background-color 0.3s ease;
}  
  
.dropdown-menu li:hover {  
  /* display: none; */
  background-color: lightgray;  
}  
  </style>
  