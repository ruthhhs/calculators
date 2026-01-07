const display = document.getElementById("display");

function add_to_display(input){
    display.value += input;
}

function evaluate_calculation(){
    try{
        display.value =eval(display.value);
    }
    catch(error){
        display.value = "Error";
    }
}

function clear_display(){
    display.value = "";
}