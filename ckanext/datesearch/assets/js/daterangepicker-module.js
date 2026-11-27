this.ckan.module('daterangepicker-module', function ($) {
    return {
        initialize: function () {
            var form = $('#dataset-search-form');
            var url = new URL(window.location.href);
            var startDate = url.searchParams.get('ext_startdate');
            var endDate = url.searchParams.get('ext_enddate');

            // Add hidden ext_startdate / ext_enddate inputs to the search form,
            // pre-filled from the URL so a new keyword search keeps the date filter.
            var hiddenInput = function (name, value) {
                var input = form.find('input[name="' + name + '"]');
                if (input.length === 0) {
                    input = $('<input type="hidden" />').attr('name', name).appendTo(form);
                }
                if (value) {
                    input.val(value);
                }
                return input;
            };
            var startInput = hiddenInput('ext_startdate', startDate);
            var endInput = hiddenInput('ext_enddate', endDate);

            var options = {
                ranges: {
                    'Today': [moment().startOf('day'), moment().endOf('day')],
                    'Yesterday': [moment().subtract(1, 'days').startOf('day'), moment().subtract(1, 'days').endOf('day')],
                    'Last 7 Days': [moment().subtract(6, 'days'), moment()],
                    'Last 30 Days': [moment().subtract(29, 'days'), moment()],
                    'This Month': [moment().startOf('month'), moment().endOf('month')],
                    'Last Month': [moment().subtract(1, 'month').startOf('month'), moment().subtract(1, 'month').endOf('month')]
                },
                startDate: startDate ? moment(startDate) : moment().subtract(29, 'days'),
                endDate: endDate ? moment(endDate) : moment(),
                showDropdowns: true,
                timePicker: true
            };

            this.el.daterangepicker(options, function (start, end) {
                // Format the dates the way Solr expects them and submit the search.
                startInput.val(start.format('YYYY-MM-DDTHH:mm:ss') + 'Z');
                endInput.val(end.format('YYYY-MM-DDTHH:mm:ss') + 'Z');
                form.trigger('submit');
            });
        }
    };
});
