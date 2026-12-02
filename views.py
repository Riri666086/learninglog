from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import EntryForm, TopicForm
from .models import Entry, Topic

def index(request):
    return render(request, 'MainApp/index.html')

@login_required
def topics(request):
    all_topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    return render(request, 'MainApp/topics.html', {'topics': all_topics})

@login_required
def topic(request, topic_id):
    selected_topic = get_object_or_404(Topic, id=topic_id, owner=request.user)
    entries = selected_topic.entry_set.order_by('-date_added')
    return render(request, 'MainApp/topic.html', {'topic': selected_topic, 'entries': entries})

@login_required
def new_topic(request):
    form = TopicForm(data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        new_item = form.save(commit=False)
        new_item.owner = request.user
        new_item.save()
        return redirect('MainApp:topics')
    return render(request, 'MainApp/new_topic.html', {'form': form})

@login_required
def new_entry(request, topic_id):
    selected_topic = get_object_or_404(Topic, id=topic_id, owner=request.user)
    form = EntryForm(data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        new_item = form.save(commit=False)
        new_item.topic = selected_topic
        new_item.save()
        return redirect('MainApp:topic', topic_id=topic_id)
    return render(request, 'MainApp/new_entry.html', {'form': form, 'topic': selected_topic})

@login_required
def edit_entry(request, entry_id):
    entry = get_object_or_404(Entry, id=entry_id, topic__owner=request.user)
    form = EntryForm(instance=entry, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('MainApp:topic', topic_id=entry.topic.id)
    return render(request, 'MainApp/edit_entry.html', {'form': form, 'entry': entry, 'topic': entry.topic})
