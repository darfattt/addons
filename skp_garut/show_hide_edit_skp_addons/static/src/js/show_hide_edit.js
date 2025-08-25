/**
 * Created by adrianto on 10/25/17.
 */

// modify default form view for models in skp_addons
odoo.define('show_hide_edit_skp_addons.skp_addons_form_view', function (require) {
    "use strict";

    var FormView = require('web.FormView');

    FormView.include({
        is_action_enabled: function(action) {
            var state_kinerja_skp_tahunan = this.model == "kinerja.skp.tahunan" && this.datarecord && (this.datarecord.state != "draft" && this.datarecord.state != "new");
            var state_kinerja_skp_bulanan = this.model == "kinerja.skp.bulanan" && this.datarecord && (this.datarecord.state != "propose" && this.datarecord.state != "realisasi");
            var state_perilaku_kerja = this.model == "perilaku.kerja" && this.datarecord && (this.datarecord.state != "propose" && this.datarecord.state != "realisasi");
            var state_tugas_tambahan_dan_kreatifitas = this.model == "tugas.tambahan.dan.kreatifitas" && this.datarecord && (this.datarecord.state != "propose" && this.datarecord.state != "realisasi");
            var state_tugas_tambahan_dan_kreatifitas_tahunan = this.model == "tugas.tambahan.dan.kreatifitas.tahunan" && this.datarecord && (this.datarecord.state != "propose" && this.datarecord.state != "realisasi");
            // don't allow edit
            if (action == 'edit') { //action == 'delete' ||
                if (state_kinerja_skp_tahunan || state_kinerja_skp_bulanan || state_perilaku_kerja || state_tugas_tambahan_dan_kreatifitas || state_tugas_tambahan_dan_kreatifitas_tahunan)
                    return false;
            }
            // call default is_action_enabled method
            return this._super.apply(this, arguments);
        },
        deleteItem: null,
        deleteItemIdx: null,
        deleteItemShown: true,
        reinit_actions: function() {
            // apply for my custom model only

            if (this.model == "kinerja.skp.tahunan" || this.model == "kinerja.skp.bulanan" || this.model == "perilaku.kerja" || this.model == "tugas.tambahan.dan.kreatifitas" || this.model == "tugas.tambahan.dan.kreatifitas.tahunan") {
                // hide/show edit button
                if (this.$buttons) {
                    if (this.is_action_enabled('edit')) {
                        if (this.$buttons.find(".o_form_button_edit").length == 0) {
                            if (this.model == "kinerja.skp.tahunan")
                                $(this.$buttons.find(".o_form_button_create").before("<button accesskey='e' class='btn btn-primary btn-sm o_form_button_edit' type='button'>Edit </button>"));
                            else
                                $(this.$buttons.find(".o_form_buttons_view").append("<button accesskey='e' class='btn btn-primary btn-sm o_form_button_edit' type='button'>Edit </button>"));
                        }
                        else {
                            this.$buttons.find(".o_form_button_edit").show();
                        }
                        if (this.$buttons.find(".o_form_button_create").hasClass("btn-primary"))
                            $(this.$buttons.find(".o_form_button_create").removeClass("btn-primary").addClass("btn-default"));
                    } else {
                        if (this.$buttons.find(".o_form_button_create").hasClass("btn-default"))
                            $(this.$buttons.find(".o_form_button_create").removeClass("btn-default").addClass("btn-primary"));
                        this.$buttons.find(".o_form_button_edit").hide();
                    }
                }

                // find delete item in sidebar's items
                if (!this.deleteItem) {
                    // form view is adding it to "other"
                    if (this.sidebar && this.sidebar.items && this.sidebar.items.other) {
                        for (var i = 0; i < this.sidebar.items.other.length; i++) {
                            // on_button_delete is used as callback for delete button
                            // it's ugly way to find out which one is delete button, haven't found better way
                            if (this.sidebar.items.other[i].callback == this.on_button_delete) {
                                this.deleteItem = this.sidebar.items.other[i];
                                this.deleteItemIdx = i;
                                break;
                            }
                        }
                    }
                }
                // hide/show delete button
                if (this.sidebar && this.sidebar.items && this.sidebar.items.other) {
                    if (this.is_action_enabled('delete')) {
                        if (!this.deleteItemShown) {
                            this.deleteItemShown = true;
                            // add delete item to sidebar's items
                            this.sidebar.items.other.splice(this.deleteItemIdx, 0, this.deleteItem);
                        }
                    } else if (this.deleteItemShown) {
                        this.deleteItemShown = false;
                        // remove delete item from sidebar's items
                        this.sidebar.items.other.splice(this.deleteItemIdx, 1);
                    }
                }
            }
        },
        reload: function() {
            var self = this;
            // run reinit_actions after reload finish
            return this._super.apply(this, arguments).done(function() {
                self.reinit_actions();
            });
        },
        do_show: function() {
            var self = this;
            // run reinit_actions after do_show finish
            return this._super.apply(this, arguments).done(function() {
                self.reinit_actions();
            });
        }
    });
});
