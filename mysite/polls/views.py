import logging
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.db import connection, transaction
from django.http import HttpResponseForbidden, HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views import generic
from django.contrib.auth.signals import user_login_failed
from django.dispatch import receiver
from django.contrib.auth.models import User

from .models import Choice, Question

logger = logging.getLogger(__name__)

""" # FLAW 5 fix: Add the following receiver to log failed login attempts
@receiver(user_login_failed)
def user_login_failed_callback(sender, credentials, **kwargs):
    logger.warning('Login failed for user "{username}" from {ip_address}'.format(
        username=credentials.get('username'),
        ip_address=kwargs.get('request').META.get('REMOTE_ADDR')
    ))
"""
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})


@login_required
def create_question(request):
    if request.method == 'POST':
        is_pinned = request.POST.get('is_pinned') == 'on'
        """
        # FLAW 1 fix: Check if the logged in user should have access to create pinned questions:
        if is_pinned and not request.user.is_staff:
            return HttpResponseForbidden()
        """
        username = request.POST.get('username')
        user = User.objects.get(username=username)
        """ FLAW 1 fix: Check if the logged in user should have access to create a question as this user:
        user = request.user
        """
        question_text = request.POST.get('question_text')
        answer_1 = request.POST.get('answer_1')
        answer_2 = request.POST.get('answer_2')
        answer_3 = request.POST.get('answer_3')
        answer_4 = request.POST.get('answer_4')
        pub_date = timezone.now()
        pinned_value = int(is_pinned)
        with transaction.atomic():
            # VULNERABLE SQL:
            sql = (
                f'INSERT INTO "polls_question" ("question_text", "pub_date", "created_by_id", "is_pinned") VALUES ("{question_text}", "{pub_date}", "{user.pk}", {pinned_value})'
            )
            """
            # FLAW 3 fix part 1: Replace the above sql statement with the following safe statement:
            # SAFE SQL:
            sql = (
                f'INSERT INTO "polls_question" ("question_text", "pub_date", "created_by_id", "is_pinned") VALUES (%s, %s, %s, %s)'
            )
            """
            with connection.cursor() as cursor:
                cursor.execute(sql)
                """FLAW 3 fix part 2: Replace the above line with:
                cursor.execute(sql, [question_text, pub_date, user.pk, is_pinned])
                """
                question_id = connection.ops.last_insert_id(
                    cursor,
                    Question._meta.db_table,
                    Question._meta.pk.column,
                )
            for answer in [answer_1, answer_2, answer_3, answer_4]:
                if answer:
                    Choice.objects.create(question_id=question_id, choice_text=answer)
    return HttpResponseRedirect(reverse('polls:index'))



class IndexView(generic.ListView):
    template_name = 'polls/index.html'
    context_object_name = 'latest_question_list'

    def get_queryset(self):
        """Return the last five published questions."""
        return Question.objects.order_by('-pub_date')[:5]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['latest_pinned_question'] = Question.objects.filter(
            is_pinned=True
        ).order_by('-pub_date').first()
        return context


class DetailView(generic.DetailView):
    model = Question
    template_name = 'polls/detail.html'


class ResultsView(generic.DetailView):
    model = Question
    template_name = 'polls/results.html'

def vote(request, question_id):
    question = get_object_or_404(Question, pk=question_id)
    try:
        selected_choice = question.choice_set.get(pk=request.POST['choice'])
    except (KeyError, Choice.DoesNotExist):
        # Redisplay the question voting form.
        return render(request, 'polls/detail.html', {
            'question': question,
            'error_message': "You didn't select a choice.",
        })
    else:
        selected_choice.votes += 1
        selected_choice.save()
        # Always return an HttpResponseRedirect after successfully dealing
        # with POST data. This prevents data from being posted twice if a
        # user hits the Back button.
        return HttpResponseRedirect(reverse('polls:results', args=(question.id,)))
