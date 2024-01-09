from pydds import DynamicData, DomainParticipant, Publisher, Topic

class CustomPublisher:
    def __init__(self):
        self.participant = DomainParticipant()
        self.publisher = Publisher(self.participant)

        self.topic = Topic(self.participant, "YourTopic", "YourTopicDataType")

    def publish_data(self):
        data = DynamicData(self.topic.data_type)

        # 데이터 설정

        self.publisher.write(data)

    def __del__(self):
        self.participant.delete()

def main():
    publisher = CustomPublisher()
    publisher.publish_data()

if __name__ == "__main__":
    main()