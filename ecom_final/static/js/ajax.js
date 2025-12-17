$(document).ready(function () {
    // Initial event listeners
    $("#first_name").on("input", validatefirstname);
    $("#last_name").on("input", validatelastname);
    $("#phone").on("input", validatephone);
    $("#email").on("input", validateemail);
    $("#password").on("input", validatepassword);

    // Validation functions
    function validatefirstname() {
        const value = $("#first_name").val().trim();
        const error = $("#first_name_error");
        const input = $("#first_name");
        if (!value) {
            error.text("First name is required.");
            input.addClass("is-invalid");
            return false;
        } else if (!/^[a-zA-Z\s]+$/.test(value)) {
            error.text("First name can only contain letters and spaces.");
            input.addClass("is-invalid");
            return false;
        }
        error.text("");
        input.removeClass("is-invalid");
        return true;
    }

    function validatelastname() {
        const value = $("#last_name").val().trim();
        const error = $("#last_name_error");
        const input = $("#last_name");
        if (!value) {
            error.text("Last name is required.");
            input.addClass("is-invalid");
            return false;
        } else if (!/^[a-zA-Z\s]+$/.test(value)) {
            error.text("Last name can only contain letters and spaces.");
            input.addClass("is-invalid");
            return false;
        }
        error.text("");
        input.removeClass("is-invalid");
        return true;
    }

    function validatephone() {
        const value = $("#phone").val().trim();
        const error = $("#phone_error");
        const input = $("#phone");
        if (!value) {
            error.text("Phone number is required.");
            input.addClass("is-invalid");
            return false;
        } else if (!/^\+?\d{10,15}$/.test(value)) {
            error.text("Please enter a valid phone number (10-15 digits).");
            input.addClass("is-invalid");
            return false;
        }
        error.text("");
        input.removeClass("is-invalid");
        return true;
    }

    function validateemail() {
        const value = $("#email").val().trim();
        const error = $("#email_error");
        const input = $("#email");
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!value) {
            error.text("Email is required.");
            input.addClass("is-invalid");
            return false;
        } else if (!emailRegex.test(value)) {
            error.text("Please enter a valid email address.");
            input.addClass("is-invalid");
            return false;
        }
        error.text("");
        input.removeClass("is-invalid");
        return true;
    }

    function validatepassword() {
        const password = $("#password").val();
        const error = $("#password_error");
        const input = $("#password");
        const minLength = 8;
        const hasUpperCase = /[A-Z]/.test(password);
        const hasLowerCase = /[a-z]/.test(password);
        const hasNumber = /[0-9]/.test(password);
        const hasSpecialChar = /[!@#$%^&*(),.?":{}|<>]/.test(password);

        if (!password) {
            error.text("Password is required.");
            input.addClass("is-invalid");
            return false;
        } else if (password.length < minLength) {
            error.text("Password must be at least 8 characters long.");
            input.addClass("is-invalid");
            return false;
        } else if (!hasUpperCase) {
            error.text("Password must contain at least one uppercase letter.");
            input.addClass("is-invalid");
            return false;
        } else if (!hasLowerCase) {
            error.text("Password must contain at least one lowercase letter.");
            input.addClass("is-invalid");
            return false;
        } else if (!hasNumber) {
            error.text("Password must contain at least one number.");
            input.addClass("is-invalid");
            return false;
        } else if (!hasSpecialChar) {
            error.text("Password must contain at least one special character (e.g., !@#$%^&*).");
            input.addClass("is-invalid");
            return false;
        }
        error.text("");
        input.removeClass("is-invalid");
        return true;
    }

    // Validate registration form
    function validateRegistrationForm() {
        const validations = [
            validatefirstname(),
            validatelastname(),
            validatephone(),
            validateemail(),
            validatepassword()
        ];
        if (!validations.every(valid => valid)) {
            $("#message").text("Please fill in the missing fields.").css("color", "red");
            return false;
        }
        $("#message").text("");
        return true;
    }

    // Set max date for dob dynamically
    // $("#dob").attr("max", new Date().toISOString().split('T')[0]);

    // AJAX for Customer Registration
    $("#register-btn").on("click", function (event) {
        event.preventDefault();

        if (!validateRegistrationForm()) {
            return;
        }
        console.log("Submit button clicked");

        // Show loading indicators
        $("#loadingSpinner").css('display', 'flex');
        $("#register-text").hide();
        $("#register-spinner").show();
        $("#register-btn").prop("disabled", true);

        // Initialize FormData object
        let formData = new FormData();
        formData.append("csrfmiddlewaretoken", $("input[name=csrfmiddlewaretoken]").val());
        formData.append("email", $("#email").val());
        formData.append("password", $("#password").val());
        formData.append("first_name", $("#first_name").val());
        formData.append("last_name", $("#last_name").val());
        formData.append("phone", $("#phone").val());
        formData.append("country_code", $("select[name=country_code]").val());
        // let profilePicture = $("#profile_picture")[0]?.files[0];
        // if (profilePicture) {
        //     formData.append("profile_picture", profilePicture);
        // }



        $.ajax({
            type: "POST",
            url: "/users/register/",
            data: formData,
            processData: false,
            contentType: false,
            dataType: "json",
            beforeSend: function () {
                $("#loadingSpinner").css('display', 'flex');
            },
            success: function (response) {
                if (response.success) {
                    alert("Registration successful! Redirecting to login...");
                    window.location.assign("/users/customer_login/");
                } else {
                    alert("Error: " + response.error);
                }
            },
            error: function () {
                alert("Something went wrong. Please try again.");
            },
            complete: function () {
                $("#loadingSpinner").hide();
                $("#register-text").show();
                $("#register-spinner").hide();
                $("#register-btn").prop("disabled", false);
            }
        });
    });

    // Admin Registration
    $("#admin-Register-btn").click(function (event) {
        event.preventDefault();

        if (!validatepassword()) {
            return;
        }

        var formData = new FormData();
        formData.append("email", $("#email").val());
        formData.append("password", $("#password").val());
        formData.append("first_name", $("#first_name").val());
        formData.append("last_name", $("#last_name").val());
        formData.append("phone", $("#phone").val());
        formData.append("country_code", $("select[name=country_code]").val());
        // let profilePicture = $("#profile_picture")[0]?.files[0];
        // if (profilePicture) {
        //     formData.append("profile_picture", profilePicture);
        // }


        formData.append("csrfmiddlewaretoken", $("input[name=csrfmiddlewaretoken]").val());


        console.log("Sent country code:", $("select[name='country_code']").val());
        console.log("Sent phone number:", $("#phone").val());

        $.ajax({
            url: "/users/admin_registration/",
            type: "POST",
            data: formData,
            processData: false,
            contentType: false,
            dataType: "json",
            success: function (response) {
                console.log("AJAX response:", response);
                if (response.success) {
                    $("#message").text(response.message).css("color", "green");
                    setTimeout(function () {
                        window.location.href = response.redirect_url;
                    }, 2000);
                } else {
                    $("#message").text(response.error).css("color", "red");
                }
            },
            error: function (response) {
                var errorMsg = response.responseJSON?.error || "An error occurred";
                $("#message").text(errorMsg).css("color", "red");
            }
        });
    });

    // AJAX for Login
    $("#login-btn").click(function (event) {
        event.preventDefault();
        let email = $("#email").val().trim();
        let password = $("#password").val().trim();

        if (!email || !password) {
            alert("Please enter both email and password.");
            return;
        }

        $("#login-btn").prop("disabled", true);

        $.ajax({
            type: "POST",
            url: "/users/customer_login/",
            data: {
                email: email,
                password: password,
                csrfmiddlewaretoken: $("input[name=csrfmiddlewaretoken]").val()
            },
            dataType: "json",
            success: function (response) {
                if (response.success) {
                    alert("Login successful! Redirecting...");
                    window.location.assign(response.redirect_url);
                } else {
                    alert("Error: " + response.error);
                }
            },
            error: function (xhr, status, error) {
                alert("Something went wrong. Please try again.");
                console.log("AJAX error:", xhr.responseText);
            },
            complete: function () {
                $("#login-btn").prop("disabled", false);
            }
        });
    });

    // AJAX for Add to Cart
    $("#add-to-cart-btn").click(function (event) {
        event.preventDefault();
        var product_id = $("input[name='product_id']").val();
        var csrf_token = $("input[name='csrfmiddlewaretoken']").val();

        $.ajax({
            url: "/cart/add_to_cart/",
            type: "POST",
            data: {
                product_id: product_id,
                csrfmiddlewaretoken: csrf_token
            },
            success: function (response) {
                alert(response.message);
                $("#cart-count").text(response.total_item);
            },
            error: function (xhr) {
                alert("Error: " + (xhr.responseJSON?.message || "Unexpected error"));
            }
        });
    });

    // Update cart summary
    function updateSummary(response) {
        $("#amount").text(response.amount.toFixed(2));
        $("#totalamount").text(response.total_amount.toFixed(2));
    }

    // Increase Quantity
    $(".plus-cart").click(function () {
        console.log("Plus button clicked!");
        let product_id = $(this).attr("pid");
        let quantityElement = $(this).siblings("#quantity");
        let currentQuantity = parseInt(quantityElement.text());
        let stock = parseInt($(this).data("stock"));
        let button = $(this);

        console.log("Current Qty:", currentQuantity, "Stock:", stock);

        if (currentQuantity < stock) {
            console.log("Sending AJAX request...");
            $.ajax({
                type: "GET",
                url: "/cart/update/",
                data: {
                    product_id: product_id,
                    action: "increase"
                },
                success: function (response) {
                    console.log("AJAX Response:", response);
                    if (response.success) {
                        quantityElement.text(response.quantity);
                        if (response.quantity >= stock) {
                            button.prop("disabled", true);
                        }
                        updateSummary(response);
                    }
                },
                error: function (xhr, status, error) {
                    console.error("AJAX Error:", error);
                    alert("Failed to update quantity!");
                }
            });
        } else {
            console.log("Max stock reached!");
            button.prop("disabled", true);
        }
    });

    // Decrease Quantity
    $(".minus-cart").click(function () {
        let product_id = $(this).attr("pid");
        let quantityElement = $(this).siblings("#quantity");

        $.ajax({
            type: "GET",
            url: "/cart/update/",
            data: {
                product_id: product_id,
                action: "decrease"
            },
            success: function (response) {
                if (response.success) {
                    if (response.quantity === 0) {
                        location.reload();
                    } else {
                        quantityElement.text(response.quantity);
                        updateSummary(response);
                    }
                }
            },
            error: function () {
                alert("Something went wrong!");
            }
        });
    });

    // Remove Item from Cart
    $(".remove-cart").click(function () {
        let product_id = $(this).attr("pid");
        $.ajax({
            type: "GET",
            url: "/cart/remove/",
            data: {
                product_id: product_id
            },
            success: function (response) {
                if (response.success) {
                    location.reload();
                }
            },
            error: function () {
                alert("Failed to remove item. Please try again.");
            }
        });
    });

    // Payment button
    $('#pay-button').click(function (event) {
        event.preventDefault();
        const amount = parseFloat($('#amount').val().trim());
        const order_id = $("input[name='order_id']").val()?.trim(); // Get order ID
        const product_id = $("input[name='product_id']").val()?.trim();
        const category_id = $("input[name='category_id']").val()?.trim();
        const quantity = parseInt($("input[name='quantity']").val()?.trim()) || 1;

        if (isNaN(amount) || amount <= 0) {
            alert('Please enter a valid amount.');
            return;
        }

        // Validate order ID exists
        if (!order_id) {
            alert('Order information is missing. Please try again.');
            return;
        }

        // const amountInPaise = Math.round(amount * 100);
        const csrfToken = $('input[name="csrfmiddlewaretoken"]').val();
        let requestData = {
            order_id: order_id, // Include order ID in request
            // amount: amountInPaise.toString(),
            csrfmiddlewaretoken: csrfToken
        };

        if (product_id && category_id) {
            requestData.product_id = product_id;
            requestData.category_id = category_id;
            requestData.quantity = quantity;
        }

        $.ajax({
            url: '/payments/create_order/',
            type: 'POST',
            data: requestData,
            success: function (data) {
                if (data.status !== "success") {
                    alert(data.message || "Error creating order");
                    return;
                }
                // Convert paisa to rupees for display
                const amountInRupees = (parseFloat(data.amount) / 100).toFixed(2);
                $('#amount-display').text("₹ " + amountInRupees);
                $('#amount').val(amountInRupees);





                const options = {
                    key: data.key,
                    amount: data.amount,
                    currency: data.currency,
                    order_id: data.order_id,
                    name: data.name,
                    description: data.description,
                    prefill: data.prefill,
                    handler: function (response) {
                        let verifyData = {
                            razorpay_order_id: response.razorpay_order_id,
                            razorpay_payment_id: response.razorpay_payment_id,
                            razorpay_signature: response.razorpay_signature,
                            csrfmiddlewaretoken: csrfToken
                        };

                        if (product_id && category_id) {
                            verifyData.product_id = product_id;
                            verifyData.category_id = category_id;
                            verifyData.quantity = quantity;
                        }

                        $.ajax({
                            url: '/payments/verify_payment/',
                            type: 'POST',
                            data: verifyData,
                            success: function (verificationResponse) {
                                if (verificationResponse.success) {
                                    window.location.href = `/payments/order_success/${verificationResponse.order_id}/`;
                                } else {
                                    alert("Payment verification failed: " + verificationResponse.error);
                                }
                            },
                            error: function (error) {
                                console.error("Verification error:", error);
                                alert("Error verifying payment.");
                            }
                        });
                    },
                    theme: {
                        color: '#F37254'
                    }
                };

                const rzp = new Razorpay(options);
                rzp.open();
            },
            error: function (error) {
                console.error('Order creation error:', error);
                alert('Error creating order: ' + (error.responseJSON?.message || ''));
            }
        });
    });

    // // Proceed to payment
    // $("#proceed-to-pay-btn").click(function (event) {
    //     event.preventDefault();
    //     console.log("Proceed to payment button clicked");
    //     const quantity = $("#quantity").text();
    //     const csrfToken = $("#csrf-token").val();
    //     const price = parseFloat($("#amount").text());
    //     const shipping = 70.00;
    //     const total = (price + shipping).toFixed(2);
    //     console.log("Total amount: ", total);

    //     $.ajax({
    //         type: "POST",
    //         url: `/order/order_form_cart/`,
    //         data: {
    //             quantity: quantity,
    //             total_price: total,
    //             csrfmiddlewaretoken: csrfToken
    //         },
    //         success: function (response) {
    //             if (response.status === "success") {
    //                 const form = $('<form>', {
    //                     method: 'POST',
    //                     action: '/cart/payment/'
    //                 });
    //                 form.append($('<input>', {
    //                     type: 'hidden',
    //                     name: 'csrfmiddlewaretoken',
    //                     value: csrfToken
    //                 }));
    //                 form.append($('<input>', {
    //                     type: 'hidden',
    //                     name: 'amount',
    //                     value: response.total_price
    //                 }));
    //                 $('body').append(form);
    //                 form.submit();
    //             } else {
    //                 alert(response.message || "Something went wrong.");
    //             }
    //         },
    //         error: function (xhr) {
    //             alert("Error: " + (xhr.responseJSON?.message || "Unexpected error"));
    //         }
    //     });
    // });

    // Utility function to enable/disable proceed button
    function updateProceedButtonState() {
        const anyChecked = $('input[name="selected_items"]:checked').length > 0;
        $("#proceed-to-pay-btn").prop("disabled", !anyChecked);
        if (anyChecked) {
            $('#pay-error-msg').hide();
        }
    }

    // On page load
    updateProceedButtonState();

    // When any checkbox is toggled
    $('input[name="selected_items"]').on('change', function () {
        updateProceedButtonState();
    });

    $("#proceed-to-pay-btn").click(function (event) {
        event.preventDefault();
        const anyChecked = $('input[name="selected_items"]:checked').length > 0;
        if (!anyChecked) {
            $('#pay-error-msg').text("⚠️ Please select at least one product before proceeding.").show();
            return;
        }
        console.log("Proceed to payment button clicked");
        const quantity = $("#quantity").text();
        const csrfToken = $("#csrf-token").val();
        const price = parseFloat($("#amount").text());
        const shipping = 70.00;
        const total = (price + shipping).toFixed(2);
        console.log("Total amount: ", total);

        $.ajax({
            type: "POST",
            url: `/order/order_form_cart/`,
            data: {
                quantity: quantity,
                total_price: total,
                csrfmiddlewaretoken: csrfToken
            },
            success: function (response) {
                if (response.status === "success") {
                    window.location.href = response.redirect_url;
                } else {
                    alert(response.message || "Something went wrong.");
                }
            },
            error: function (xhr) {
                alert("Error: " + (xhr.responseJSON?.message || "Unexpected error"));
            }
        });
    });


    // Cart item selection
    $('input[name="selected_items"]').on('change', function () {
        let cartId = $(this).val();
        let isChecked = $(this).is(':checked');
        let csrfToken = $('#csrf-token').val();

        $.ajax({
            url: `/cart/toggle-cart-item/`,
            method: "POST",
            data: {
                cart_id: cartId,
                is_active: isChecked,
                csrfmiddlewaretoken: csrfToken
            },
            success: function (response) {
                console.log(response.message);
                $.ajax({
                    url: "/cart/totals/",
                    method: "GET",
                    success: function (data) {
                        $('#amount').text(data.amount);
                        $('#totalamount').text(data.total_amount);
                    }
                });
            },
            error: function (xhr, status, error) {
                console.error("Error:", error);
            }
        });
    });

    // Quantity selection
    const quantitySelect = $('#quantity');

    const priceElement = $('#product-price');
    const totalPriceElement = $('#total-price');

    quantitySelect.change(function () {
        const quantity = parseInt($(this).val());
        const unitPrice = parseFloat(priceElement.text());
        if (!isNaN(quantity) && !isNaN(unitPrice)) {
            const total = (quantity * unitPrice).toFixed(2);
            totalPriceElement.text(total);
        } else {
            totalPriceElement.text('0.00');
        }
    });

    // Handle Place Order + Redirect to Delivery Address Form
    $("#go-to-payment-btn").click(function (event) {
        event.preventDefault();

        const quantity = $("#quantity").val();


        const productId = $("input[name='product_id']").val();
        const categoryId = $("input[name='category_id']").val();
        const csrfToken = $("input[name='csrfmiddlewaretoken']").val();

        if (!quantity) {
            alert("Please select a quantity.");
            return;
        }

        console.log("Sending order request with:", {
            productId: productId,
            categoryId: categoryId,
            quantity: quantity
        });

        $.ajax({
            type: "POST",
            url: `/order/order_form/${productId}/${categoryId}/`,
            data: {
                quantity: quantity,
                csrfmiddlewaretoken: csrfToken
            },
            success: function (response) {
                console.log("Order response:", response);
                if (response.redirect_url) {
                    window.location.href = response.redirect_url;
                } else {
                    alert("Unexpected response format. Please try again.");
                }
            },
            error: function (xhr, status, error) {
                console.error("AJAX Error:", {
                    status: status,
                    error: error,
                    response: xhr.responseText,
                    statusCode: xhr.status
                });

                let errorMsg = "An error occurred while processing your request.";

                if (xhr.responseJSON && xhr.responseJSON.message) {
                    errorMsg = xhr.responseJSON.message;
                } else if (xhr.status === 400) {
                    errorMsg = "Bad request - please check your input.";
                } else if (xhr.status === 500) {
                    errorMsg = "Server error - please try again later.";
                }

                alert(`Error: ${errorMsg}\n\nCheck console for details.`);
            }
        });
    });

    // Review submission
    $('#submit-button').click(function (event) {
        event.preventDefault();
        const rating = $('#rating').val();
        const comment = $('#comment').val().trim();
        const csrfToken = $('input[name="csrfmiddlewaretoken"]').val();

        if (!rating || !comment) {
            $('#message').html(`<div class="alert alert-danger">Please fill all fields.</div>`);
            return;
        }

        $.ajax({
            url: `/reviews/submit/${productId}/`,
            method: "POST",
            data: {
                rating: rating,
                comment: comment,
                csrfmiddlewaretoken: csrfToken
            },
            success: function (response) {
                $('#message').html(`<div class="alert alert-success">${response.message}</div>`);
                $('#review-form')[0].reset();
                $('#rating').val('');
                $(".star").removeClass("fa-star text-warning").addClass("fa-star-o");

                const starsHtml = '★'.repeat(response.review.rating) + '☆'.repeat(5 - response.review.rating);
                const newReviewHtml = `
                    <div class="card mt-3">
                        <div class="card-body">
                            <strong>${response.review.username}</strong><br>
                            <span class="text-warning">${starsHtml}</span>
                            <p class="mt-2">${response.review.comment}</p>
                        </div>
                    </div>
                `;
                $('#review-section').prepend(newReviewHtml);
            },
            error: function (xhr) {
                let errorMsg = xhr.responseJSON?.error || "Something went wrong. Please try again.";
                $('#message').html(`<div class="alert alert-danger">${errorMsg}</div>`);
            }
        });
    });
});