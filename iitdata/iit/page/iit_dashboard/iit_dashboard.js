frappe.pages['iit_dashboard'].on_page_load = function(wrapper) {
    $(wrapper).empty();

    $('<iframe>', {
        src: '/assets/iitdata/iit_dashboard/index.html',
        id: 'react_app_frame',
        style: 'width:100%; height:100vh; border:none;'
    }).appendTo(wrapper);
};


// window.location.replace('https://cdis.iitk.ac.in/iitmis/')

