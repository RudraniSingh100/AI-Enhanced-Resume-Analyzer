document.addEventListener('DOMContentLoaded', function() {
    const fileInput = document.querySelector('input[type="file"]');
    const allowedExtensions = ['pdf', 'docx'];

    fileInput.addEventListener('change', function() {
        const fileName = fileInput.value.split('\\').pop();
        const fileExtension = fileName.split('.').pop().toLowerCase();

        if (!allowedExtensions.includes(fileExtension)) {
            alert('Invalid file type. Please upload a PDF or DOCX file.');
            fileInput.value = '';
        }
    });
});
