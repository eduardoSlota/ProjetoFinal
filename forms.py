from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, SelectField, TextAreaField, BooleanField, DecimalField
from wtforms.validators import DataRequired, Email, EqualTo, Length, Optional

class LoginForm(FlaskForm):
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=4)])
    role = SelectField('Tipo', choices=[('company','Empresa'), ('user','Usuário')], validators=[DataRequired()])
    submit = SubmitField('Entrar')

class RegisterForm(FlaskForm):
    name = StringField('Nome', validators=[DataRequired(), Length(min=2)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Senha', validators=[DataRequired(), Length(min=4), EqualTo('confirm', message='As senhas devem coincidir')])
    confirm = PasswordField('Confirme a senha')
    role = SelectField('Tipo', choices=[('company','Empresa'), ('user','Usuário')], validators=[DataRequired()])
    submit = SubmitField('Registrar')

class ServiceForm(FlaskForm):
    title = StringField('Título', validators=[DataRequired()])
    description = TextAreaField('Descrição', validators=[Optional()])
    price = DecimalField('Preço', validators=[Optional()], places=2)
    active = BooleanField('Ativo', default=True)
    submit = SubmitField('Salvar serviço')
