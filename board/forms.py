
from django import forms
from .models import Qna, QnaComment


class QnaForm(forms.ModelForm):
    class Meta:
        model = Qna
        fields = ['author', 'title', 'content']

        labels = {
            'author': '닉네임',
            'title': '제목',
            'content': '내용',
        }

        widgets = {
            'author': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '닉네임을 입력하세요.',
            }),
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '제목을 입력하세요.',
            }),
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 10,
                'placeholder': '내용을 입력하세요.',
            }),
        }


class QnaCommentForm(forms.ModelForm):
    class Meta:
        model = QnaComment
        fields = ['content']

        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': '댓글을 입력하세요.',
                'aria-label': '댓글',
            }),
        }
