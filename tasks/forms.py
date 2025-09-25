from django import forms
from phonenumber_field.modelfields import PhoneNumber
from phonenumber_field.widgets import PhoneNumberPrefixWidget
from tasks.models import Student,Course,Profile,Club,ImageModel


class StyledFormMixin:
    default_classes = (
        "border-2 border-gray-300 w-full rounded-lg "
        "px-4 py-3 shadow-sm focus:outline-none focus:border-rose-500 focus:ring-2 focus:ring-rose-500 "
        "transition duration-200"
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_styled_widgets()

    def apply_styled_widgets(self):
        for field_name, field in self.fields.items():
            common_class = (
                "border-2 border-gray-300 w-full px-4 py-3 rounded-lg shadow-sm "
                "focus:outline-none focus:border-rose-500 focus:ring-2 focus:ring-rose-500"
            )

            # TextInput
            if isinstance(field.widget, forms.TextInput):
                field.widget.attrs.update({
                    'class': common_class,
                    'placeholder': f'Enter {field.label.lower()}'
                })
            # PhoneNumberPrefixWidget
            elif isinstance(field.widget, PhoneNumberPrefixWidget):
                field.widget.attrs.update({
                    'class': common_class,
                    'placeholder': f'Enter {field.label.lower()}'
                })
            # Textarea
            elif isinstance(field.widget, forms.Textarea):
                field.widget.attrs.update({
                    'class': f"{common_class} resize-none",
                    'placeholder': f'Enter {field.label.lower()}',
                    'rows': field.widget.attrs.get('rows', 3)
                })
            # DateInput
            elif isinstance(field.widget, forms.DateInput):
                field.widget.attrs.update({
                    'class': common_class,
                    'type': 'date'
                })
            # Select
            elif isinstance(field.widget, forms.Select):
                field.widget.attrs.update({
                    'class': common_class
                })
            # Others
            else:
                field.widget.attrs.update({'class': common_class})

# class TaskForm(forms.ModelForm):
#     class Meta:
#         model = Task
#         fields = "__all__"

# class StudentForm(StyledFormMixin, forms.ModelForm):
#     phn_num = PhoneNumberField(
#         label="Phone Number",
#         initial='+880', 
#         help_text="Select your country code and enter your phone number."
#     )
#     class Meta:
#         model = Student
#         fields = "__all__"
#         widgets = {
#             'date_of_birth': DateInput(attrs={'type': 'date'}),
#             'gender': forms.Select(choices=[
#                 ('','--Select Gender--'),
#                 ('Male', 'Male'),
#                 ('Female', 'Female'),
#                 ('Other', 'Other')
#             ]),
#             'home_address': forms.Textarea(attrs={'rows': 3})
#         }


class StudentProfileForm(StyledFormMixin,forms.ModelForm):
    class Meta:
        model = Student
        fields = ['name','email','phn_num','course','clubs']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-input'}),
            'email': forms.EmailInput(attrs={'class': 'form-input'}),
            'phn_num': forms.TextInput(attrs={'class': 'form-input'}),
            'course': forms.Select(attrs={'class': 'form-select'}),
            'clubs': forms.SelectMultiple(attrs={'class': 'form-multiselect'})
        }
    
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        self.fields['course'].queryset = Course.objects.all()
        self.fields['clubs'].queryset = Club.objects.all()


class ProfileForm(StyledFormMixin,forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['date_of_birth', 'home_address', 'photo']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date', 'class': 'form-input'}),
            'home_address': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 3}),
            'photo': forms.FileInput(attrs={'class': 'form-input'}),
        }



class ImageModelForm(forms.ModelForm):
    class Meta:
        model = ImageModel
        fields = ['name','image']