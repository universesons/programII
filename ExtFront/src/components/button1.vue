<script setup>

import { ref } from 'vue';
    const btnStyle = ref({
        backgroundColor:'rgb(220,220,220)'
    });
    const handleMouseOver=()=>{
        btnStyle.value.backgroundColor='rgb(192,192,192)';
    };
    const handleMouseLeave=()=>{
        btnStyle.value.backgroundColor='rgb(220,220,220)';
    };

</script>
<template>
    <button @mouseover="handleMouseOver" @mouseleave="handleMouseLeave" :style="btnStyle"><i class="bi bi-caret-right-fill"></i>运行</button>
</template>

<style scoped>
button {  
  padding: 10px 20px;  
  font-size: 16px;  
  border: none;  
  cursor: pointer;  
  border-radius: 5%;
}  
.bi{
    font-size: larger;
}
</style>