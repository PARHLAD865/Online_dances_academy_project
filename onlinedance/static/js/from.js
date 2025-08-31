$(document).ready(function(){
    var i = 1;
    $('#add').click(function(){
        i++;
        $('#dynamic_field').append('<tr id="row'+i+'"><td>Additional Info:</td><td><input type="text" name="additional_info[]" class="form1" placeholder="Additional Info"></td><td><button type="button" name="remove" id="'+i+'" class="btn btn-danger btn_remove">X</button></td></tr>');
    });
    
    $(document).on('click', '.btn_remove', function(){
        var button_id = $(this).attr("id");
        $('#row'+button_id).remove();
    });
    
    $("#danceForm").submit(function(event){
        var mobilePattern = /^\+91[6-9]\d{9}$/;
        var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        
        var mobile = $("#mobile").val();
        var email = $("#email").val();
        
        if (!mobilePattern.test(mobile)) {
            alert("Invalid mobile number! It should start with +91 and be followed by 10 digits.");
            event.preventDefault();
        }
        
        if (!emailPattern.test(email)) {
            alert("Invalid email format!");
            event.preventDefault();
        }
    });
});
