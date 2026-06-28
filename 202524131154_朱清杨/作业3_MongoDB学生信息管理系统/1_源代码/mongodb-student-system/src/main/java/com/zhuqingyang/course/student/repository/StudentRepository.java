package com.zhuqingyang.course.student.repository;

import com.zhuqingyang.course.student.model.Student;
import org.springframework.data.mongodb.repository.MongoRepository;

import java.util.List;
import java.util.Optional;

public interface StudentRepository extends MongoRepository<Student, String> {
    Optional<Student> findByStudentNo(String studentNo);

    boolean existsByStudentNo(String studentNo);

    List<Student> findByNameContainingIgnoreCaseOrStudentNoContainingIgnoreCaseOrResearchDirectionContainingIgnoreCase(
            String name, String studentNo, String researchDirection
    );
}
